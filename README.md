# MCmod2 · 双云端协作

Codex 和 Google Antigravity 各自从 GitHub 读取同一份任务单，分别提交独立 PR，再互相审查。任一方可以担任负责人。无需两台云主机互相访问，无需在个人电脑安装 CLI。

**当前任务** [001 · 验证双方能否交接](duo/tasks/001.json) ｜ **状态** 等待两端接入。仓库目前没有 Minecraft 模组源码。

## 第一次使用

分别授权两端访问 Sakura1694/MCmod2。首次只需读代码，交付时需要创建分支和 PR 的权限。每边粘贴一次对应的启动词。

### 发给 Antigravity

> 在私有仓库 Sakura1694/MCmod2 读取 duo/cloud 分支，先报告该分支实际 HEAD 和 duo/tasks/001.json 中你的任务。按 duo/GUIDE.md 执行 001 的 agy 部分，从同一基线创建 duo/001/agy，只交付你负责的文件，提交 PR 到 duo/cloud。不要合并，不修改 main。如无法访问，明确报告卡在哪一步，不要猜测另一方进度。

### 发给 Codex

> 在 Sakura1694/MCmod2 读取 duo/cloud 分支，按 duo/GUIDE.md 执行 001 的 codex 部分，创建 duo/001/codex，只提交你的文件，开 PR 到 duo/cloud。检查另一方是否已交付，如已交付就审查差异。不要合并，不修改 main。

两端均有成果后，给任意一方发「检查 MCmod2 的 001，汇总双方 PR、冲突、测试结果和待确认事项，不合并」。[查看 PR](https://github.com/Sakura1694/MCmod2/pulls)

## 后续开发

让负责人读取 [操作指南](duo/GUIDE.md)，使用 [任务示例](duo/tasks/001.json) 将一个需求拆成两部分。将下一份任务单提交至 duo/cloud，再给另一边发任务编号即可。新任务开始前先确定项目源码和授权范围。

GitHub 负责共享任务和代码。这里没有常驻调度器，也不会自动启动另一个平台的现有会话。没有后台触发能力时，需要分别启动两个会话。已启动的会话也不保证持续轮询。两个 AI 如果共用同一 GitHub 身份，审查意见写普通评论，不能充当独立的审批人。
