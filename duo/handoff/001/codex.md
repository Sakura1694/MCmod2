# 001 · Codex 交接

基线 `c1507995c78b2e7d27c046c2941307841b7ec0de`。已从私有仓库重新克隆 duo/cloud，读取 README.md、duo/GUIDE.md、duo/tasks/001.json 及 duo/bridge.py。当前只有协作文件，无模组源码。

- 实际执行 `python3 duo/bridge.py brief 001 codex`，确认只允许本人改动 duo/handoff/001/codex.md。另一方只需交付 duo/handoff/001/agy.md。
- 初次执行 `python3 duo/bridge.py check 001` 时尚无双方交付分支，返回 1，表示等待，不代表验收通过。在临时仓库模拟两份独立交接，返回 0，额外修改 README.md 时返回 1。
- 待 Antigravity 核对同一个基线并报告实际权限。需要先更新远端跟踪分支，再检查双方实际交付。范围检查通过后仍须人工审查。
- 本次仅增加此文件。放弃该分支即可回退。未连接对方云端运行时，未验证自动唤醒。
