// Apple Silicon offline renderer. 4x MSAA geometry passes are cached by exposure phase.
// Keep stdout strictly raw RGBA8 so a partial render can also be piped to ffmpeg.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <fstream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Texture = id<MTLTexture>;
using Pipeline = id<MTLComputePipelineState>;
using Buffer = id<MTLBuffer>;
using Device = id<MTLDevice>;
constexpr int slots = 40, period = 90, samples = 4;
constexpr MTLPixelFormat fp = MTLPixelFormatRGBA16Float;
constexpr MTLPixelFormat depth = MTLPixelFormatDepth32Float;
struct Cue {
    float x, y, scale, angle, height, elevation, azimuth, alpha, kind, u, jet, beam;
};
using Exposures = array<Cue, slots>;
struct Mesh {
    Buffer v, i;
    uint32_t count = 0;
    void read(Device d, string path) {
        ifstream in(path, ios::binary);
        in.exceptions(ios::badbit | ios::failbit);
        uint32_t vertices;
        in.read(reinterpret_cast<char *>(&vertices), 4);
        in.read(reinterpret_cast<char *>(&count), 4);
        if (!vertices || !count || count % 3 || vertices > 16000000 || count > 45000000)
            throw runtime_error("Invalid mesh " + path);
        v = [d newBufferWithLength:vertices * 44ull options:MTLResourceStorageModeShared];
        i = [d newBufferWithLength:count * 4ull options:MTLResourceStorageModeShared];
        in.read(static_cast<char *>(v.contents), v.length);
        in.read(static_cast<char *>(i.contents), i.length);
    }
};
static void fail(NSString *msg) { throw runtime_error(msg.UTF8String ?: "Metal error"); }
struct Film {
    Device device;
    id<MTLCommandQueue> queue;
    id<MTLLibrary> shaders;
    id<MTLDepthStencilState> zTest;
    id<MTLRenderPipelineState> draw;
    array<Mesh, 4> models;
    Texture z, color, ground, result;
    array<array<Texture, 2>, period> cached = {};
    array<Exposures, period> cues;
    Pipeline composite, optics;
    Texture negative, shore;
    int width, height;
    Texture image(MTLPixelFormat format, MTLTextureUsage usage, int aa = 1, bool cpu = false) {
        auto tex = [MTLTextureDescriptor texture2DDescriptorWithPixelFormat:format
                                                                      width:width
                                                                     height:height
                                                                  mipmapped:NO];
        if (aa != 1) {
            tex.textureType = MTLTextureType2DMultisample;
            tex.sampleCount = aa;
        }
        tex.usage = usage;
        tex.storageMode = cpu ? MTLStorageModeShared : MTLStorageModePrivate;
        Texture t = [device newTextureWithDescriptor:tex];
        if (!t)
            fail(@"Cannot allocate frame");
        return t;
    }
    Pipeline kernel(NSString *fn) {
        NSError *err = nil;
        auto function = [shaders newFunctionWithName:fn];
        if (!function)
            fail(fn);
        auto p = [device newComputePipelineStateWithFunction:function error:&err];
        if (!p)
            fail(err.localizedDescription);
        return p;
    }
    // Volumetric field in camera space. The same buffers are reused for the
    // nearly static high clouds and the expanding near-pad condensation.
    static constexpr int nx = 320, ny = 384, nz = 152;
    using Blobs = array<array<float, 8>, 64>;
    array<Blobs, 2> blobs;
    Pipeline density, light, integrate, cellular, exportField;
    Texture field, shadow, cells, randomMap, sky, initial, flow;
    Texture volume(MTLPixelFormat format, int w = nx, int h = ny, int d = nz, bool cpu = false) {
        auto t = [MTLTextureDescriptor new];
        t.textureType = MTLTextureType3D;
        t.pixelFormat = format;
        t.width = w;
        t.height = h;
        t.depth = d;
        t.storageMode = cpu ? MTLStorageModeShared : MTLStorageModePrivate;
        t.usage = cpu ? MTLTextureUsageShaderRead : (MTLTextureUsageShaderRead | MTLTextureUsageShaderWrite);
        Texture tex = [device newTextureWithDescriptor:t];
        if (!tex)
            fail(@"Cannot allocate volume");
        return tex;
    }
    void atmospherics(const string &data) {
        ifstream in(data + "/volume.bin", ios::binary);
        if (!in.read(reinterpret_cast<char *>(blobs.data()), sizeof(blobs)))
            fail(@"Missing volume curves");
        cellular = kernel(@"worley");
        density = kernel(@"densityMap");
        exportField = kernel(@"writeField");
        light = kernel(@"lightMap");
        integrate = kernel(@"integrate");
        field = volume(MTLPixelFormatRG16Float);
        shadow = volume(MTLPixelFormatR16Float);
        const int size = 128;
        randomMap = volume(MTLPixelFormatRGBA8Unorm, size, size, size, true);
        vector<uint32_t> bytes(size * size * size);
        uint32_t rnd = 4126737;
        for (auto &word : bytes) {
            rnd ^= rnd << 13;
            rnd ^= rnd >> 17;
            rnd ^= rnd << 5;
            word = rnd;
        }
        [randomMap replaceRegion:MTLRegionMake3D(0, 0, 0, size, size, size)
                     mipmapLevel:0
                           slice:0
                       withBytes:bytes.data()
                     bytesPerRow:size * 4
                   bytesPerImage:size * size * 4];
        const int dim = 192;
        cells = volume(MTLPixelFormatR16Float, dim, dim, dim);
        auto buffer = [queue commandBuffer];
        auto enc = [buffer computeCommandEncoder];
        [enc setComputePipelineState:cellular];
        [enc setTexture:randomMap atIndex:0];
        [enc setTexture:cells atIndex:1];
        [enc dispatchThreads:MTLSizeMake(dim, dim, dim) threadsPerThreadgroup:MTLSizeMake(8, 8, 2)];
        [enc endEncoding];
        [buffer commit];
    }
    void smoke(id<MTLCommandBuffer> buffer, Texture __strong &tex, int frame) {
        if (!tex)
            tex = image(fp, MTLTextureUsageShaderRead | MTLTextureUsageShaderWrite);
        auto &lobes = blobs[frame >= 0];
        auto enc = [buffer computeCommandEncoder];
        [enc setBytes:&frame length:sizeof(frame) atIndex:0];
        [enc setBytes:&lobes length:sizeof(lobes) atIndex:1];
        [enc setTexture:randomMap atIndex:0];
        [enc setTexture:field atIndex:1];
        [enc setTexture:shadow atIndex:2];
        [enc setTexture:tex atIndex:3];
        [enc setTexture:cells atIndex:4];
        [enc setComputePipelineState:density];
        [enc dispatchThreads:MTLSizeMake(nx, ny, nz) threadsPerThreadgroup:MTLSizeMake(8, 8, 2)];
        [enc setComputePipelineState:light];
        [enc dispatchThreads:MTLSizeMake(nx, ny, nz) threadsPerThreadgroup:MTLSizeMake(8, 8, 2)];
        [enc setComputePipelineState:integrate];
        [enc dispatchThreads:MTLSizeMake(width, height, 1) threadsPerThreadgroup:MTLSizeMake(16, 8, 1)];
        [enc endEncoding];
    }
    Film(int w, string data, string src, bool fields) : width(w), height(w * 16 / 9) {
        device = MTLCreateSystemDefaultDevice();
        if (!device || ![device supportsTextureSampleCount:samples])
            fail(@"Metal MSAA unavailable");
        queue = [device newCommandQueue];
        NSError *err = nil;
        NSString *code = [NSString stringWithContentsOfFile:@(src.c_str())
                                                   encoding:NSUTF8StringEncoding
                                                      error:&err];
        if (!code)
            fail(err.localizedDescription);
        shaders = [device newLibraryWithSource:code options:nil error:&err];
        if (!shaders)
            fail(err.localizedDescription);
        if (err)
            fprintf(stderr, "%s\n", err.localizedDescription.UTF8String);
        auto pipeline = [MTLRenderPipelineDescriptor new];
        pipeline.rasterSampleCount = samples;
        pipeline.colorAttachments[0].pixelFormat = fp;
        pipeline.depthAttachmentPixelFormat = depth;
        pipeline.vertexFunction = [shaders newFunctionWithName:@"project"];
        pipeline.fragmentFunction = [shaders newFunctionWithName:@"surface"];
        draw = [device newRenderPipelineStateWithDescriptor:pipeline error:&err];
        if (!draw)
            fail(err.localizedDescription);
        auto dd = [MTLDepthStencilDescriptor new];
        dd.depthCompareFunction = MTLCompareFunctionLess;
        dd.depthWriteEnabled = YES;
        zTest = [device newDepthStencilStateWithDescriptor:dd];
        z = image(depth, MTLTextureUsageRenderTarget, samples);
        color = image(fp, MTLTextureUsageRenderTarget, samples);
        atmospherics(data);
        result = image(MTLPixelFormatRGBA8Unorm, MTLTextureUsageShaderWrite, 1, true);
        if (fields)
            return;
        composite = kernel(@"compose");
        optics = kernel(@"lens");
        negative = image(fp, MTLTextureUsageShaderRead | MTLTextureUsageShaderWrite);
        auto plate = [MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatRGBA8Unorm
                                                                        width:2160
                                                                       height:320
                                                                    mipmapped:NO];
        plate.storageMode = MTLStorageModeShared;
        plate.usage = MTLTextureUsageShaderRead;
        shore = [device newTextureWithDescriptor:plate];
        vector<uint8_t> pixels(2160 * 320 * 4);
        ifstream fg(data + "/coast.rgba", ios::binary);
        if (!fg.read(reinterpret_cast<char *>(pixels.data()), pixels.size()))
            fail(@"Missing camera bank");
        [shore replaceRegion:MTLRegionMake2D(0, 0, 2160, 320)
                 mipmapLevel:0
                   withBytes:pixels.data()
                 bytesPerRow:2160 * 4];
        int idx = 0;
        for (const auto &name : {"ground", "stack", "ship", "booster"})
            models[idx++].read(device, data + "/" + name + ".mesh");
        ifstream in(data + "/cues.bin", ios::binary);
        if (!in.read(reinterpret_cast<char *>(cues.data()), sizeof(cues)))
            fail(@"Missing cues");
    }
    void raster(id<MTLCommandBuffer> buffer, Texture __strong &tex, const Exposures &frame, int lo, int hi) {
        if (tex)
            return;
        tex = image(fp, MTLTextureUsageShaderRead | MTLTextureUsageRenderTarget);
        auto pass = [MTLRenderPassDescriptor renderPassDescriptor];
        auto dst = pass.colorAttachments[0];
        dst.texture = color;
        dst.resolveTexture = tex;
        dst.loadAction = MTLLoadActionClear;
        dst.storeAction = MTLStoreActionMultisampleResolve;
        dst.clearColor = MTLClearColorMake(0, 0, 0, 0);
        pass.depthAttachment.texture = z;
        pass.depthAttachment.loadAction = MTLLoadActionClear;
        pass.depthAttachment.storeAction = MTLStoreActionDontCare;
        pass.depthAttachment.clearDepth = 1;
        auto enc = [buffer renderCommandEncoderWithDescriptor:pass];
        [enc setRenderPipelineState:draw];
        [enc setDepthStencilState:zTest];
        for (const Cue &c : frame) {
            if (c.kind < lo || c.kind > hi || c.alpha <= 0 || c.scale <= 0)
                continue;
            const auto &mesh = models.at(int(c.kind));
            [enc setVertexBuffer:mesh.v offset:0 atIndex:0];
            [enc setVertexBytes:&c length:sizeof(c) atIndex:1];
            [enc drawIndexedPrimitives:MTLPrimitiveTypeTriangle
                            indexCount:mesh.count
                             indexType:MTLIndexTypeUInt32
                           indexBuffer:mesh.i
                     indexBufferOffset:0];
        }
        [enc endEncoding];
    }
    void renderLayer(int frame, unsigned char *bytes) {
        auto buffer = [queue commandBuffer];
        smoke(buffer, flow, frame);
        auto enc = [buffer computeCommandEncoder];
        [enc setComputePipelineState:exportField];
        [enc setTexture:flow atIndex:0];
        [enc setTexture:result atIndex:1];
        [enc dispatchThreads:MTLSizeMake(width, height, 1) threadsPerThreadgroup:MTLSizeMake(16, 8, 1)];
        [enc endEncoding];
        read(buffer, bytes);
    }
    void render(int index, unsigned char *bytes) {
        auto buffer = [queue commandBuffer];
        auto &frame = cues.at(index % period);
        auto &layer = cached.at(index % period);
        raster(buffer, ground, frame, 0, 0);
        raster(buffer, layer[0], frame, 1, 1);
        raster(buffer, layer[1], frame, 2, 3);
        if (!sky)
            smoke(buffer, sky, -1);
        if (!initial)
            smoke(buffer, initial, 0);
        if (index != 0)
            smoke(buffer, flow, index);
        auto enc = [buffer computeCommandEncoder];
        [enc setComputePipelineState:composite];
        [enc setBytes:&frame length:sizeof(frame) atIndex:0];
        [enc setBytes:&index length:sizeof(index) atIndex:1];
        [enc setTexture:ground atIndex:0];
        [enc setTexture:layer[0] atIndex:1];
        [enc setTexture:layer[1] atIndex:2];
        [enc setTexture:negative atIndex:3];
        [enc setTexture:shore atIndex:7];
        [enc setTexture:sky atIndex:4];
        [enc setTexture:initial atIndex:5];
        [enc setTexture:(index == 0 ? initial : flow) atIndex:6];
        [enc dispatchThreads:MTLSizeMake(width, height, 1) threadsPerThreadgroup:MTLSizeMake(16, 8, 1)];
        [enc setComputePipelineState:optics];
        [enc setTexture:negative atIndex:0];
        [enc setTexture:result atIndex:1];
        [enc dispatchThreads:MTLSizeMake(width, height, 1) threadsPerThreadgroup:MTLSizeMake(16, 8, 1)];
        [enc endEncoding];
        read(buffer, bytes);
    }
    void read(id<MTLCommandBuffer> buffer, unsigned char *bytes) {
        [buffer commit];
        [buffer waitUntilCompleted];
        if (buffer.status != MTLCommandBufferStatusCompleted)
            fail(buffer.error.localizedDescription);
        [result getBytes:bytes
             bytesPerRow:4 * width
              fromRegion:MTLRegionMake2D(0, 0, width, height)
             mipmapLevel:0];
    }
};
int main(int argc, char **argv) {
    @autoreleasepool {
        if (argc != 7 && argc != 8) {
            fprintf(stderr, "Usage: render width first count step mesh-dir shader.metal [clouds]\n");
            return 2;
        }
        try {
            int width = stoi(argv[1]), first = stoi(argv[2]), count = stoi(argv[3]), step = stoi(argv[4]);
            bool fields = argc == 8 && string(argv[7]) == "clouds";
            if (width < 144 || width > 2160 || width % 9 || first < (fields ? -1 : 0) || count < 1 ||
                step < 1)
                throw runtime_error("Invalid frame range or width");
            auto start = chrono::steady_clock::now();
            Film film(width, argv[5], argv[6], fields);
            vector<unsigned char> data(film.width * film.height * 4);
            for (int k = 0; k < count; k++)
                @autoreleasepool {
                    int f = first + k * step;
                    if (fields)
                        film.renderLayer(f, data.data());
                    else
                        film.render(f, data.data());
                    if (fwrite(data.data(), 1, data.size(), stdout) != data.size())
                        return 1;
                    if (k < 3 || k % 30 == 29 || k + 1 == count)
                        fprintf(stderr, "%d/%d (f%d)  %.3fs\n", k + 1, count, f,
                                chrono::duration<double>(chrono::steady_clock::now() - start).count());
                }
            return 0;
        } catch (const exception &e) {
            fprintf(stderr, "%s\n", e.what());
            return 1;
        }
    }
}
