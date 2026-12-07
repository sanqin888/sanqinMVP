# FI-MAC — 单次安装窗口的精确 sudoers 授权候选（2026-12-05）

> **状态：EXACT_ARGV_SUDOERS_CANDIDATE_LOCAL / CI_NOT_RUN / NOT_INSTALLED / NO_PRODUCTION_CHANGE / FIRST_INSTALL_NO-GO。** 本文仅描述源码候选和未来需要独立批准的运维步骤；不能直接在生产 VM 上执行。当前 `sudo` 版本仍以现场只读 `sudo -V` 为准，2026-11-09 生产曾报告 1.9.9。

## 1. 合同及一次性的准确含义

用户批准采用 **Ubuntu 22.04 / sudo 1.9.9 兼容的精确命令行 sudoers 授权**，不为此升级系统 `sudo`，不扩大 `NOPASSWD: ALL`。本次仅在已有 Runtime/Ops 所有者中新增**离线纯文本渲染器** `ops/release/sanq_install_sudoers.py`；不读用户私钥、生产状态或 AWS 凭据，也不在目标 VM 安装规则。

- `--purpose submit`：仅渲染一次指定来源 `source-sha`（严格 40 个小写十六进制）与 `retention-id`（严格 64 个小写十六进制）对应的 `installation-submit` 命令行。它是**有写入效果**的受控入口，公开 Mac `submit` 尚未接线。
- `--purpose evidence`：单独渲染与同样身份绑定的 `installation-evidence-query` 只读原件观察调用。不得将两条规则笼统合并成一个永久放行项；对应 Mac `evidence` 已由 [PR #3088](https://github.com/sanqin888/sanqinMVP/pull/3088) 经 CI #7879 SUCCESS 合并 `dev@f5aa21f2`，但尚未安装于生产，生产权限与 bootstrap 尚未具备。
- **最重要：sudoers 本身没有“只能调用一次”的状态机制**。这里“单次安装”指**只能在单个已批准维护窗口、针对单一来源及单一保留材料 ID 的一个准确命令行授予临时能力**，并在有审计记录的结束/异常路径按审批撤销。只有现有 VM `_installation_namespace`、源与材料完整性、原两锁、单事务/未知不可重交等逻辑才能约束重复提交；**不能**仅凭临时 NOPASSWD 把安装说成绝对一次性。
- 规则只允许 `ubuntu` 以 `root` 身份执行准确 `/usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/<source>/ops/release/install_minimal_executor.py <installation-submit|installation-evidence-query> --source-sha <source> --retention-id <retention>`。不接受任意参数、通配符、正则表达式、目录替代、其他用户及 shell 命令；同一次渲染只输出**一条**授权。
- 文件只包含候选规则；**仍须确认 Python 解释器及 bootstrap 全链的 root 所有权、权限、不可经非 root 可写目录替换、签名/Manifest/source 验证、原始 VM 安装器状态与锁**。sudoers 验的是 **python3 命令行**，它并不会认证解释器传入的脚本正文。

## 2. 开发环境的离线生成方法（不是生产执行指令）

在已审阅的 Git 工作树根目录，仅渲染到终端进行代码审阅（下面为语义占位符，不是已授权运行 ID）：

```sh
/usr/bin/python3 -I -S -B ops/release/sanq_install_sudoers.py \
  --purpose submit \
  --source-sha <本次审阅批准的准确40位小写SHA> \
  --retention-id <本次审阅批准的准确64位小写retention-id>
```

可将 `--purpose submit` 换成 `--purpose evidence` **分别**审阅，不应同时为二者创建两条长期保留的授权。该脚本不会自动写文件、使用 `sudo`、调用 AWS 或启动 VM 安装。

候选规则仅包含（示意，**不是可直接粘贴使用的配置**）：

```text
# ...
ubuntu ALL=(root) NOPASSWD: /usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/<approved-source>/ops/release/install_minimal_executor.py installation-submit --source-sha <approved-source> --retention-id <approved-retention>
```

只采用绝对路径、准确命令和固定顺序，避免 sudo 1.9.9 无法支持的参数正则与旧版 `fnmatch` 跨参数匹配风险。根据 Ubuntu 22.04 的 `sudoers(5)`，有指定参数时 sudoers 必须匹配完整参数串；`*` 可跨参数边界匹配，因此本方案完全不用通配符。

## 3. 将来现场安装/撤销的独立门禁（本批不执行）

1. **安装前单独审批**：核当前 VM 和环境身份、`sudo -V`、cloud-init 生成规则、`/etc/sudoers.d/sanq-backup`、完整现有 `sudo -l -U ubuntu`；**首先确认 G3 已完成生产密码 sudo 切换，现有 `ubuntu NOPASSWD: ALL` 真正消失且普通 `sudo -n id -u` 被拒**。否则新精确例外并不能收紧已有广泛权限，必须停止。审准本次**准确** SHA、retention、用途、维护窗口及负责人；先核最新业务一致性备份与 AWS 实例快照确实可恢复，不能把 G3 豁免误用于其他恢复门禁。
2. **身份与来源审查**：原 bootstrap `/opt/sanq/install-bootstrap/<SHA>` 及其父目录、入口 `install_minimal_executor.py`、`/usr/bin/python3` 的 root 所有权/模式和不可替换性；与 reviewed source/Manifest、安装意图及 VM 双锁/无残留事务吻合。不存在或不符则不得安装授权。
3. **候选审核**：在受保护的离线暂存位置审阅一条完整的规则、准确命令及精确目的；再由**已获得独立授权的现场管理员**按 `root:root 0440` 放入专用 `/etc/sudoers.d/zz-sanq-fi-exact`（文件名不带点号/备份后缀），原位保留 cloud-init/backup 授权。先验证候选 `visudo -cf <候选路径>`，再 `visudo -c` 检查全部配置与顺序；验证 `sudo -l -U ubuntu` 的有效授权匹配正确。此处不提供自动覆盖/安装脚本，防止误伤现役 sudo。
4. **严格执行边界**：仅已完成独立快照、Mac 离机耐久性及人工审核的正式操作者通道才能提出单次提交；**不得为了“测试权限”执行 `installation-submit`、尝试多次或使真实业务冻结**。非交互 `sudo -n` 只为准确命令提供所需有限例外；日常其他 sudo 操作仍需密码，SSH 仍只允许公钥。
5. **撤销与事故**：维护窗口结束或命令返回 UNKNOWN/中断时，**禁止自动重试、停止未知 manager、清 marker 或恢复业务**。仅获授权 root 操作员审核现有会话与日志后撤销**本轮专用** sudoers，复查 `visudo -c`、`sudo -l -U ubuntu` 确认例外不再存在且备份 helper 仍可用；保留事故/审计材料，不删除事务记录。撤销本身需独立访问与应急回退通道；不得使用全局 NOPASSWD 修复异常。
6. **范围外**：生成候选、CI PASS、安装权限与真实运行是四个独立状态。本批不授权生产系统修改、AWS 防火墙、SSH 密钥、Runtime 首次安装或 sudoers 的写入。实际部署须专门提交权限变更方案、真实退回路径并取得用户另一笔明确授权。

## 4. 自动化测试与剩余风险

新增 `ops/release/tests/test_sanq_deploy_install_sudoers.py`：核生成结果与原 `sanq_install_live.fixed_operation` 精确一致；每次仅一个固定用途；禁止 `* ? [ $` 等匹配字符、无 `NOPASSWD: ALL`；测试大小写、长度、注入、未知/重复参数、CLI 纯 stdout。由既有 CI `ops-checks` 的 Python 3.14.10 与 3.10 回归负责源码验证，不替代真实 Ubuntu 22.04/sudo 1.9.9 `visudo` 解析及后续精确授权/拒绝测试。

**未完成门禁**：`evidence` 真机特权调用与授权、正式公开 `submit` 活通道、AWS 手动快照真实性、Mac 离机证据与 root 历史终态链、sudoers 安装时序和撤销实演、G5 正式 `status` E2E、生产 sudo 切换批准。所有生产状态维持 **NO-GO**。
