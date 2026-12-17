import sharp from 'sharp'
import { recipes } from './prepare.mjs'

const id = process.argv[2]
if (!Object.hasOwn(recipes, id)) throw new Error('Unknown flight model')
const preview = await sharp('output/spacecraft/' + id + '/card.png').resize(600,450)
  .webp({ quality: 95, alphaQuality: 100, effort: 6 })
  .toFile('public/models/thumbnails/' + id + '.webp')
console.log(id, preview.width, preview.height, preview.size)
