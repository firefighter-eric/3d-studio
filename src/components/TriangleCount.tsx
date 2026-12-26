import { Triangle } from 'lucide-react'

const number = new Intl.NumberFormat('zh-CN')

export function TriangleCount({ count, combined = false }: { count: number; combined?: boolean }) {
  return <span className="triangle-count" title={combined ? '机身和当前镜头的三角面总数' : '模型三角面数'}>
    <Triangle size={12} aria-hidden="true" />
    {combined && '机身与镜头合计 '}{number.format(count)} 三角面
  </span>
}
