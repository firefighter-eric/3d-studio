# 构建、发布与回退

[文档总览](README.md) · [开发指南](DEVELOPMENT.md) · [测试指南](TESTING.md)

日常发布只需一个 PR。需要分件审查时，先把各件合入汇总分支，最后一次合入 `main`。两条路线都由 Vercel 的 Git 集成部署，合并后无需再手动发布。

## 合并前

使用 Node.js 24。首次安装或锁文件变化时运行 `npm ci`。保留工作区已有改动，只暂存本次相关文件。

```sh
git status --short
git diff --check
npm run verify
git diff --cached --check
npm run preview
```

`verify` 自动运行测试、检查类型并构建 `dist/`。`preview` 使用现有构建，按[测试指南](TESTING.md)用本机已登录的 Chrome 验收。模型 PR 应包含建模源、交付 GLB、预览、清单与说明。构建直接使用 `public/` 中的资产和解码器。不要提交 `output/`、`dist/`、凭据、缓存或临时导出文件。项目只交付三维模型与实时动画，不生成 MP4。

- **普通 PR**　从最新 `main` 分出工作分支，直接向 `main` 提交 PR。说明改动、验收结果和未覆盖范围。检查实际 diff、CI 和预览，评审通过后合并。
- **飞机批次**　从最新 `main` 建立汇总分支，例如 `codex/aircraft-batch-polish`。每架从汇总分支最新提交分出，使用同一 `codex/aircraft-batch-` 前缀，单独提 PR 回汇总分支。批次内用 `npm run verify:aircraft` 和本地预览逐架验收。全部通过后，从汇总分支向 `main` 提一个发布 PR，运行完整的 `npm run verify`。用合并提交保留逐架记录。

[GitHub Actions](../.github/workflows/ci.yml) 按 PR 目标分支选取检查范围。同一 PR 有新提交时取消过期检查。直接推送 `main` 不经过 PR 检查，请走上述 PR 流程。

[vercel.json](../vercel.json) 按[分支规则](https://vercel.com/docs/project-configuration/git-configuration) 跳过飞机批次分支的自动部署。其他分支沿用项目设置。Vercel 使用 `npm ci` 和 `npm run build`，不重复执行全套测试。项目采用 Vite、hash 路由，无需应用环境变量。

## Production 核对

合并后核对 [GitHub 仓库](https://github.com/firefighter-eric/3d-studio) 的 `main` 和 Vercel 项目绑定。同步本地 `main` 时保留未提交改动。以下项目全部通过后才能记为已发布。

| 检查项 | 通过条件 |
| --- | --- |
| 部署 | 团队、项目、仓库和目标提交 SHA 一致，Production 为 `READY`，[正式站](https://3d-studio-hazel.vercel.app/) 及其他正式域名均指向该部署 |
| 页面 | 从列表进入受影响的详情，直接刷新后名称、数量、面数、操作和实际渲染均正常 |
| 文件 | 逐项取回正式站的模型与预览，和交付文件逐字节比对，解码器和动画资源可用 |
| 交互 | 按改动检查旋转、近看、动作、场景接入和窄屏。动画改动还应测试暂停、回退、镜头、接触、重播与音效 |

核验完成后，按 [AGENTS.md](../AGENTS.md) 仅保留最新正式部署，再检查域名和线上功能。把日期、PR、合并提交、测试、网址、保留及删除的部署 ID 和未验证范围记录在 `output/`。同批各件引用同一份部署记录。

## 发布失败与回退

检查失败日志和域名指向，保留已验证版本。需要回退时，优先恢复仍可用的已验证部署。清理完成后，从已验证的历史提交重新部署，再逐项核对正式站。源码通过回退 PR 恢复，保留共享分支历史和其他任务的改动。
