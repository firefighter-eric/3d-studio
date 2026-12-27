import { ArrowRight, ArrowUpRight, Gamepad2, Layers } from 'lucide-react'
import { fromBase } from '../scale/links'
import { assetById, baseInstances, scenes } from '../data/catalog'
import type { AssetId, SceneInstance } from '../data/catalog'
import { WorldCanvas } from '../components/StudioCanvas'
import { ModelLink } from '../components/Interface'
import { TriangleCount } from '../components/TriangleCount'
import { libraryModelById } from '../data/model-library'

export function SceneLibrary({ additions, enter, goModels }: { additions: SceneInstance[]; enter: () => void; goModels: () => void }) {
  const scene = scenes[0]
  return <>
    <section className="hero-showcase scene-hero">
      <div className="hero-visual scene-visual"><WorldCanvas preview instances={[...baseInstances, ...additions]} /></div>
      <div className="hero-copy"><span className="catalog-id">TRANQUILITY BASE</span><h2>静海<br />发射基地</h2><p>在月色与群山之间，<br />为下一次出发做好准备。</p><div className="category-line">月面基地<span>·</span>{baseInstances.length + additions.length} 个模型实例</div><div className="scene-entry"><button className="button primary" onClick={enter}>进入场景<ArrowUpRight size={20} /></button><a className="button secondary" href={fromBase(additions.map(i => i.assetId))}>真实比例</a></div></div>
      <div className="hero-bottom"><span className="quiet-status"><span className="status-dot" />可以自由探索的三维空间</span><span className="subtle-note">由模型库中的素材组合而成</span></div>
    </section>
    <div className="section-heading"><h2>这个世界的组成</h2><button className="text-link" onClick={goModels}>前往模型库<ArrowUpRight size={16} /></button></div>
    <div className="asset-reference-row">{scene.assetIds.map(id => <div key={id}>
      <Layers size={20} /><span>{assetById[id].name}</span>
      <small>{baseInstances.filter(instance => instance.assetId === id).length + additions.filter(instance => instance.assetId === id).length} 个实例</small>
      <TriangleCount count={libraryModelById[id].triangles} />
    </div>)}</div>
    <div className="editorial-note"><h3>一个模型，无限种组合。</h3><p>在模型页选择素材，就能把它们加入发射基地。<br />你的新增布局会保留在当前浏览器。</p></div>
  </>
}

export function GameLibrary({ playGame, playRace, viewModel }: { playGame: () => void; playRace: () => void; viewModel: (id: AssetId) => void }) {
  return <>
    <div className="game-library-grid">
      <article className="game-library-card">
        <div className="game-card-visual race-card-visual"><img src={libraryModelById['formula-r1'].preview} alt="赤焰 R1 赛车三维预览" width="600" height="450" /></div>
        <div className="game-card-copy">
          <h2>湛蓝大奖赛</h2>
          <p>与五位对手，角逐海岸线上的方格旗。</p>
          <p className="game-card-meta">街机赛车 · 漂移和道具 · 约 2 分钟</p>
          <div className="game-card-actions">
            <button className="button primary" onClick={playRace}><Gamepad2 size={18} />进入赛车大厅<ArrowRight size={16} /></button>
            <ModelLink onClick={() => viewModel('formula-r1')}>查看赛车模型</ModelLink>
          </div>
        </div>
      </article>
      <article className="game-library-card">
        <div className="game-card-visual flight-card-visual"><img src="/models/thumbnails/starflight.webp" alt="星际穿行的战斗机与敌舰" width="647" height="289" /></div>
        <div className="game-card-copy">
          <h2>星际穿行</h2>
          <p>从静海基地启航，突破星际防线。</p>
          <p className="game-card-meta">单人街机 · 三重防线 · 约 2–3 分钟</p>
          <div className="game-card-actions">
            <button className="button primary" onClick={playGame}><Gamepad2 size={18} />开始游戏<ArrowRight size={16} /></button>
            <ModelLink onClick={() => viewModel('rocket')}>查看使用模型</ModelLink>
          </div>
        </div>
      </article>
    </div>
  </>
}
