# Runtime 最小执行器工具交付与安装合同

## 2027-01-02 UTC — R4-P7-C 单轮源码候选实施（本地待审，CI PENDING，现场 NO-GO）

用户已明确授权限定三项受信源码的源码实现及配套回归、现场辅助工具，尚未授权此次远端提交、双端归档/激活或真正现场操作。基线 `dev@0e198ebbfaed109999e406ff7378896583a05713`（P7-B PR #3155 / CI #8044 已全绿）。固定候选 round：`17e2e1fd2060d52676695f94`；不复用 P6-D 或其他历史轮次。以下旧方案小节保留为设计历史，若有“待源码授权/未生成 round”以本节为准。

- 受信 22 项仅改变 `sanq_outer_live_mutations.py`、`sanq_outer_session_cli.py`、`sanq_outer_bound_entry.py`。候选源码硬开关为 True，但必须是 exact Scope + 固定 round；其他轮次、无 Scope、主开关 False 均拒绝。实际 VM/Mac phase、绑定入口、逐动作 writer 均独立 gate；双方 hello 和 preflight 报告有效 gate。签名、时限、原双锁、Protection、rclone 严格指纹及原动作白名单保持不变。VM 持锁检测 durable admission/round/preview，拒绝跨 nonce 消费；exit 必须绑定原 isolate admission，已有任何额外同轮 admission 即拒绝。不能把源码 gate 当成操作授权。
- 外置 `sanq_outer_p7_field_prepare.py` 使用精确固定 launcher、独立审阅的 candidate Git commit/manifest、旧 P6-D archive、旧 P6 helper SHA；只接受正好三项差异。禁止自动创建快照、运行 Protection、操作 Timer 或审批。提供 270min 计划/budget、precheck/arm/materialize、五个固定 Mac phase、create-only attempt/result、VM incident 只读观察和受限 recover-original；若没有任何 root admission/round/preview、原外围及 paused Timer 被真实重核，允许无签名或仅完整验证 VM witness bundle 的事故分类进入单独人工确认的观察路径。复核 incident SHA、创建事故 attempt 标记后才提示另一个 VM terminal 一次性人工 start；其他/未完成/已消费 exit 均不可自动恢复、不可重放动作、不承诺 signed exit 或最终业务 PASS。实际未知状态可能直接拒绝输出结果；保留原件。需要现场另行核准具体工具字节、证据、独立授权与窗口。
- 补充 `test_sanq_outer_p7_field_admission.py`（12 个隔离测试方法；gate/错轮、wire 绑定、入口拒绝、跨 nonce 消费、预算、工具回执与事故分类），适配既有关闭态回归；保持真实 signed SSH lab 的独立 synthetic Scope 有效 gate 为 False（无 Scope 也拒绝），现有 lab 用例不删。新增测试同时进入固定 CPython 3.14.10 CI lane 和通用 release discovery。当前仅静态审阅，CI 尚未运行；尚未证明实际完整 _serve_mac/_serve_vm 正向写入及事故恢复端到端，不人为制造生产故障。
- 原 19 项受信源码、固定 launcher/交付成员、正式 installer、sudoers、生产 Timer、实际入口/历史档、严格 rclone、DB/应用/依赖保持不变。候选未安装，**实际生产入口 LIVE_MUTATION_ENABLED 仍 False**；canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO；不晋级 main、发布 image 或部署。待用户授权提交 PR→dev、两套实际 CI 全绿后才编制 exact Git 22-source manifest 和双端切换材料；切换、写入现场和关闭候选另行独立授权。

## 2027-01-02 UTC — R4-P7-C 正式外围隔离与独立安全退出准入方案（本地待审，待源码授权）

前置 P7-B [PR #3155](https://github.com/sanqin888/sanqinMVP/pull/3155) final head `1181fb721c3b7c3b45913bad7f1faba5111fa3dd` / [CI #8044](https://github.com/sanqin888/sanqinMVP/actions/runs/53250687683) 实际 SUCCESS（10/10 jobs；3.14.10 lane 新增 12/12、system Python 与 3.10 release discovery 各 2185/2185），已 squash 合并 `dev@0e198ebbfaed109999e406ff7378896583a05713`。下方 P7-B 的本地待审/CI PENDING 为历史。正向现场仍仅 P6-D read-only/preflight 与独立恢复 CLOSED；P7-B 是 fixture CI，非正式退出现场证据。

P7-C 设计提案限定未来候选最多 3 项既有受信源码（writer/session CLI/bound entry），增加单新 round 准入、不扩大写白名单，不改 launcher/config schema/固定交付成员/安装器/sudoers。待独立授权、实际 CI、exact Git 22-source manifest、双端留存原 P6-D 根与候选核验、独立现场激活授权；entry sourceCommit 不冒认原 install source，旧 P6 helper gate=false 不适用。候选暂未生成或实施。

LIVE_MUTATION_ENABLED=False、canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO。当前 22 受信源码、固定 launcher/交付成员、安装器、sudoers、严格 rclone、历史材料、CI/依赖/DB 均未改；本地待审，未提交推送，不晋级 main、不发布 Image。未来候选实现、远端交付、材料激活与真实现场操作各自授权。

## 2027-01-02 UTC — R4-P7-B 签名 Timer 恢复交接组合回归（本地待审，CI PENDING）

P7-A 已经 PR #3154 / CI #8042（最终 head `42ac1dd6590cd7d2fcbf4f4c9336548e09680522`）全绿并合并；本批基线 `9bb22989bcd6e52a7841e7edbf9443fad21cd8d1`。P7-B 是本地待审的隔离回归增量，尚无本批 CI PASS，不代表正式出口或生产准入。

新增隔离签名 Timer 交接回归及现有 3.14.10 lane 显式调用；22 项受信源码和固定交付成员、启动器、正式安装器、sudoers 均不变，无新的受信源码清单或交付材料切换。本批 CI 待核验；不得凭 fixture 结果认定真实生产 root 信任、SSH 或 Timer 现场验收已完成。

生产门禁保持 `LIVE_MUTATION_ENABLED=False`，G5 NOT RUN，D4 / Google Drive DB 额外完整回读 DEFERRED。未改 22 项受信源码、正式安装器、固定交付成员、sudoers 或生产运行状态；不晋级 main、不发布镜像。下一阶段需要独立审查及授权。

## 2027-01-02 UTC — R4-P7-A 正式外围隔离/独立退出准入审计（本地待审）

前置文档 [PR #3153](https://github.com/sanqin888/sanqinMVP/pull/3153) head `434d14b95801f04350cf5101584e2bc19cfba257` / [CI #8040](https://github.com/sanqin888/sanqinMVP/actions/runs/53245876291) SUCCESS（文档范围 1 成功 / 9 跳过），合并 dev `ef893685be1e096afddbf3f1ef229454c6652cbb`。P6-D 真实正向只读及独立 Timer 恢复 FIELD_VERIFIED / CLOSED。新分支 `docs/runtime-r4-p7-readiness` 静态核对正式 witness/isolate/review/exit 与分层 live gate、完整组合证据缺口；P6 外置 helper 强制 gate=false，仅支持一次 preflight 和未改变外围的独立恢复，不可当正式 signed exit。原 witness/intent 最长 30min，isolate 准入 24min，不能沿用原 136min 准备窗口或延长 grant；完整组合先独立规划预算/材料/故障处置。优先补齐隔离非生产 fixture 内实际 signed Timer handoff 组合及异常验证，再另行审阅并授权 gate/新受信材料/真实现场写入。当前仅增补 P6-D CLOSED round `7cb5271deeb6c197cb699b9b` 到外置 helper 的拒绝集及 1 项原 plan 不能进入 host action 回归，原 pin、预算、22 受信源、固定交付成员、安装器、sudoers、CI、依赖与 DB/业务边界不改；现场副本未换、项目测试/CI 未运行、未提交推送。LIVE_MUTATION_ENABLED=False、canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO，不晋级 main、不发布 Image。详 [R4-P7-A 准入审计](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2027-01-02 UTC — R4-P6-D 新协议完整正向只读现场通过（FIELD_VERIFIED / CLOSED；文档本地待审）

状态续记：外置辅助工具 [PR #3152](https://github.com/sanqin888/sanqinMVP/pull/3152) final head `94c41424357dd54fdf4ad0a88b5488e0cf65150f` / [CI #8038](https://github.com/sanqin888/sanqinMVP/actions/runs/53220942993) SUCCESS、dev `20cf29f304fba6b11816667e4cf0f58e52b4ff0c`，下方 P6-D PENDING 为历史。另授权三 Timer 固定 UTC 07:30/08:30/09:30 与可能 catch-up，原 unit/状态独立归档；apt-upgrade/backup 补执行成功、原 R3 独立只读 11/11 + second readback、原外围/严格 rclone 通过，非本轮 Protection。Mac/VM 显式获准保留式归档 P6-A、原 reference 保留、新 22-source commit `d79bab797d598cc092fe870a2f43fce316d1374e` / manifest `1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e` 双端激活、固定 launcher/21 其他源码/签名信任不变。新停业授权 round `7cb5271deeb6c197cb699b9b`，fresh AWS 独立见证、prewindow、arm、一次 R3 Protection（SHA `09603acee2bda1229136cc679e80c460f66caffc288eac3ce0f63d882a7047dc`，本地3/3，Config/Nginx 完整远端2/2，DB DEFERRED）、双端 Scope/Config 一致、真实固定 Mac/VM 正向 `READ_ONLY_PREFLIGHT_OBSERVED` / exit0 / 12.525s；独立 `INDEPENDENT_TIMER_RECOVERY_PASS`，三个 NO_NEW_TRIGGER_OBSERVED、stableIdle、原外围不变。历史 P6-A 保留，本轮封闭不重放。离机私有证据包 `SanQ-R4-P6D-evidence-7cb5271d.zip` 已归档（13 个成员，SHA256 `3e77fdfdaf268a30118911db67925229c94c01c71dca2d4a0dbc5ccf804ff1f4`），含两份独立 AWS witness 原始 JSON、实际生成 Protection 脚本及经核验的现场证据，未进入 Git；Scope/Config、已消费 attempt marker 等现场原件原位保留，回显摘录不冒充完整原始文件。仅正向只读现场 VERIFIED，正式 signed witness/isolate/review/exit/install、真实签名 Timer 恢复组合与故障验收不提前放行。LIVE_MUTATION_ENABLED=False、canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO。仅 docs-only 本地收口，不改受信源码/正式交付/安装器/sudoers/CI/依赖/DB，不晋级 main、不发布 Image，待审阅及远端授权。详 [完整现场证据、调度变更及验收边界](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。

## 2027-01-01 — R4-P6-C CI VERIFIED / R4-P6-D 新协议现场准入准备（本地待审）

[PR #3151](https://github.com/sanqin888/sanqinMVP/pull/3151) final head `84fc8e35e298ed20e3165110cb22b7fe74758135` / [主 CI #8036](https://github.com/sanqin888/sanqinMVP/actions/runs/53205942517) SUCCESS / [独立真实 SSH lab #3](https://github.com/sanqin888/sanqinMVP/actions/runs/53205942526) SUCCESS（14/14 synthetic signed scenarios, canExecute=false、intent 保留、preflight/review 正向、4 个坏 ACK 无准入），squash dev `d79bab797d598cc092fe870a2f43fce316d1374e`。独立核两份 Git blob bytes / SHA-1 / SHA256，P6-A 原 22 manifest `d70e003fcec1b1b93cb77b2dfc450cdf5cfd69147af52c2588819da53d7fc783` 与历史一致；新 22-source manifest `1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e`；原 21 源/固定 launcher 不变，仅 session_cli 按原授权变更（新 SHA256 `539cef3cf70fb3a8fbffff7ce7749ff537884b4d972227c97cf3e8df09e5c7ed`）。仅更新外置现场准备 helper 固定新 source commit/manifest、封闭 `1609c47875f90a284eefe447`、新增三项离线回归和现场保留式归档/双端换源方案；原有 17 回归与所有 guard/预算、R3 安装/历史/信任 pins、正式交付不变，本批 22 source/launcher/安装器/sudoers/依赖/DB 无变更。尚未运行本批 CI、未推送、未修改现场；需独立现场归档/源刷新授权并再获新的停业窗口 + fresh R3 Protection 授权，随后全新只读 preflight/独立 Timer 恢复。历史 P6-A FIELD_VERIFIED 保留，新协议 FIELD PENDING，synthetic review 不等于正式组合验收。LIVE_MUTATION_ENABLED=False、canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO。详 [最新验收合同及固定 pin/现场归档方案](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2027-01-01 — R4-P6-A 现场验收通过（FIELD_VERIFIED / CLOSED；文档本地待审）

`dev@a61cd5aeb6306cd8f2f65c2c159238f65cbaef90`，PR #3147 / [CI #8027](https://github.com/sanqin888/sanqinMVP/actions/runs/53096560404) SUCCESS；真实 Mac/VM 新版辅助工具按核准原件完成双端 plan/precheck、fresh AWS 手工快照及独立只读 witness、prewindow 11/11 + second readback、arm、一次原 R3 Protection（本地 3/3、Config/Nginx 完整回读 2/2、DB DEFERRED）、同 Scope/Config create-only、固定入口唯一正向 preflight。新 round `1609c47875f90a284eefe447`，Protection SHA `3ab6753919134189b42a84011ba29ab5792284fbecb1cbc43a0329b474b8c0e6`；`READ_ONLY_PREFLIGHT_OBSERVED` / exit 0，完整会话 wall 12.405s；独立 `INDEPENDENT_TIMER_RECOVERY_PASS`，三个 NO_NEW_TRIGGER_OBSERVED、stableIdle、原外围不变。证据独立核验及私有归档，历史 PENDING 刷新为现场通过；本轮结束不重放，私有材料原位保留。初次本地 signer 缺失仅重载原 agent identity 后通过；原 builder 非确定性键序差异已独立重建实际脚本逐字节核准，无校验放宽。只有本轮 R4-P6-A 完结；正式 signed witness/isolate/exit、完整隔离/复业组合及断线故障组合未运行，G5 NOT RUN、D4/Google Drive DB DEFERRED、`LIVE_MUTATION_ENABLED=False` / `canExecute=false` / `restoreProven=false`、PRODUCTION NO-GO。正式 installer、固定交付成员、原 22 source、sudoers、依赖、DB、业务架构不变；本次只进行验收文档收口，后续另获授权。详 [完整现场证据与验收矩阵](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2027-01-01 — R4-P6-A 现场准备工具收口（本地待审，实际正向 preflight PENDING）

基线 `dev@605c5c457be4994d8443637ec9779e3ff115c0dc`。P6-A 两个已结束 round：`b2a06752` 在 rclone 完整指纹差异处 fail-closed（未暂停 Timer/未备份）；重取 prewindow、同一新鲜 snapshot 的新只读 witness 后 `59c5a0f2` fresh R3 Protection PASS（一次 Timer pause、一次 backup、本地 3/3、Config/Nginx 完整远端 2/2、DB DEFERRED；原件 SHA `cc9ff525064df4db08c85f06d16b8041acd20629708a41ed7adff1b206f34488`）。两端预算检查均在私有材料发布前拒绝过期窗口，完整正向会话未运行。独立恢复观察脚本先因 role/文件名映射错误与不完整粘贴停止；已核准修正版真实 `INDEPENDENT_TIMER_RECOVERY_PASS`、三 Timer stableIdle、三个 NO_NEW_TRIGGER_OBSERVED、原外围不变，非 signed exit/restore proof。旧轮保留且禁止重放。

本批仅新增独立 `ops/release/sanq_outer_field_prepare.py` 与聚焦合成回归：提前审核/传输、唯一计划/窗口/所有 input digest、严格预算（4560s/2460s/1860s + 原独立恢复 3600s；不延长原 session 1800s），fresh prewindow 最后采集并保留严格 rclone 指纹，原外置 R3 builder 不改、AWS 手工/只读身份不改；同一工具生成两端 create-only scope/config/候选，Mac fixed TTY 唯一 preflight attempt marker + 原 launcher，VM 独立 read-only Timer observer（正确 role 映射、暂停原 clock、人工 start 一次、稳定 catch-up、允许保留 partial private material）。不是新生产启动器，不包含 Timer、backup、isolate、exit、install writer，不修改 launcher/22 source（仍为 `6144cfc9`）、固定交付成员、sudoers、SSH、依赖、业务模块/兼容债务。原 gate `False`、canExecute/restoreProven=false、G5 NOT RUN、D4/DB DEFERRED、PRODUCTION NO-GO；未推送/未执行生产，MCP 不运行 tests，CI PENDING、辅助工具现场待验。详 [P6-A 实况证据、后续窗口及操作模板](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2026-12-31 — R4-P5-C 现场日志阻断修正（CI SUCCESS / 专项 FIELD_VERIFIED；完整会话待验）

**原本地审阅记录（历史状态）：** R4-P5-C 仅更新既有独立外层四个源码模块（tagged_http、bound_entry、live_mutations、session_cli）及测试；launcher 字节与 22 源文件成员名、正式安装器、固定 Bootstrap/Runtime/helper/drop-in/Kit/Mac 交付成员、sudoers、签名格式/信任身份保持不变。真实旧 P4-C 签名/SSH/sudo/历史/Protection 已通过，preflight 在 Ubuntu `/var/log` metadata 被拒，三 Timer 独立恢复 PASS。新 source SHA 与 manifest/config pin 必须在最终远端 commit 上两端重新审核布置，保留旧轮次原件；不允许现场 chmod/chown、任意信任组、替代 launcher 或开启 gate。 `LIVE_MUTATION_ENABLED=False`、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、`restoreProven=false`、PRODUCTION NO-GO；未提交/推送、未改生产。详 [R4-P4-C/P5 现场验收合同](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。

**合并与现场状态续记（覆盖以上历史本地待审状态）：** 已审核 `dev@6144cfc952039df6ee7bf33bb396645359a1c37c`（PR #3145 / [CI #8023](https://github.com/sanqin888/sanqinMVP/actions/runs/53050084488) SUCCESS）。两端 22 源码新 manifest `d70e003fcec1b1b93cb77b2dfc450cdf5cfd69147af52c2588819da53d7fc783`、原 launcher/信任/host pin 复核及新版固定 SSH/profile/identity/sudo、absent-config 拒绝 PASS。原旧轮次已恢复三 Timer 并结束。操作者选择持续停业期间不新建快照、不新执行备份、不暂停 Timer；最新只读 prewindow 不是新 R3 Protection。VM 使用新版真实 SourceLoader 与原归档 Protection 历史身份，实际 `log_anchor(runner, original.pins)` 返回 `R4_P5C_LOG_ANCHOR_FIELD_PASS`（专项整体 0.205s，master PID 3005254、device 66305/inode 1291147，前后 Timer 状态、原 Protection 不变，新 config/round 缺失）。仅该阻断项 `FIELD_VERIFIED`，不是完整正向 preflight 或签名隔离/退出；实际全会话预算、断线/子进程、P4-A/B/C 组合及签名 Timer catch-up 仍待验。下一窗口必须独立核最新准确源码及现实身份，另获 fresh R3 Protection、新 scope/config/candidate 和窗口授权，先走完整只读 preflight；不可旧轮次重放或用停业推导旧备份是新鲜 Protection。正式 installer、固定交付成员、sudoers、依赖、DB 与现有 gate 不变；`LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、PRODUCTION NO-GO。本次仅同步验收文档，无生产操作。 详 [R4-P5 阶段收口验收合同](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。

## 2026-12-31 — R4-P4-C 最终候选入口（本地待审）

基线 `bb4b972def098442911080d6420d25cd013da9a5`（PR #3143 已合并）。工具合同：新增外层私有 source launcher、独立配置/签名/同会话协议、历史 anchor、独立 timer observer，仍不进入固定交付成员或改变正式安装器/sudoers。 `feat/runtime-r4-p4c-final-entry` 本地源码/测试/差异审阅，CI PENDING；真实 SSH/sudo、Mac/VM 信任配置、端到端时间预算及现场组合 NOT RUN。保留 LIVE_MUTATION_ENABLED=False、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO；未提交远端，未执行生产操作。详 [R4-P4-C 最终入口与现场验收合同](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2026-12-27 UTC — R4-P4-C 实况保护接线（本地待审）

P4-C 原件/候选会话 [PR #3142](https://github.com/sanqin888/sanqinMVP/pull/3142) 最终 head `46ba25d42934ce17a5cd4f311e73fb330f109f13` / [CI #8017](https://github.com/sanqin888/sanqinMVP/actions/runs/52116669121) SUCCESS，squash 合并 dev `9be36237ad1bf067421440a495e86046b3ba9f46`。本轮 `feat/runtime-r4-p4c-foundation` 复用真实 R3 Protection 现有字段与 installer 原只读 helper，在同进程原双锁下核 retained/current archive、18 Runtime 文件、配置、外部备份和 systemd 定义，校验三个本地备份原始 bytes/gzip/必需成员/parity/隔离前 26h 新鲜度、真实 timer/service clock、MCP、Docker 全局 inventory/restart policy 及监听；隔离前与关键 guard 重新观察，退出时不以原备份年龄阻断，Timer 恢复后须 waiting/idle/success 且无 queued job，不自动 start timer。Clover 新代际后最长 30s 只读等监听，不重启或重试 Docker。原 R3 历史事故归档/旧 bootstrap 受信 pin、固定 SSH source launcher、实际 signer 配置及跨端进程终止仍待，完整现场验收 NOT RUN，不能仅翻转 gate；本地回归未运行、CI 待。正式安装器、固定交付成员、sudoers、依赖/DB 不变；LIVE_MUTATION_ENABLED=False，G5 NOT RUN、正式 D4/Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO。 详 [R4-P4-C 实况保护合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-C 独立候选入口（已合并 dev / CI #8017 SUCCESS）

P4-B [PR #3141](https://github.com/sanqin888/sanqinMVP/pull/3141) 最终 head `1fbbb17e0c2c4dd2573476431fe3e2ca78ce5746` / [CI #8015](https://github.com/sanqin888/sanqinMVP/actions/runs/52106423722) SUCCESS，squash 合并 dev `2ea2efe4f38e50d6f5bdea1ddd885a686a58875b`。P4-C 本地分支 `feat/runtime-r4-p4c-bound-entry`：复用 R3 原 Protection 精确摘要及 root 私有原件、原 LivePins/Origin 证书与 VM 签名 evidence 绑定；Mac consumed intent、VM witness 原件生产候选、双端签名 challenge/reply 及受限单次 pipe、同进程双锁状态机组装、历史签名只读退出审查。新签名消息沿用原 signer roles/namespace，不部署信任根或私钥，不修改正式 installer、固定交付成员、sudoers、依赖/DB。新增 14 个 synthetic 测试方法，MCP 未执行，CI 待；实际受信 launcher/签名配置与 R3 foundation 的 retained/backup parity、MCP/listener 等实况保护、端到端进程终止和 timer 独立恢复交互尚待收口，不能仅翻转 live gate 即上线。LIVE_MUTATION_ENABLED=False，G5 NOT RUN、正式 D4/Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO。 详 [R4-P4-C 候选集成合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-B 外围证据接口（已合并 dev / CI #8015 SUCCESS）

P4-A [PR #3140](https://github.com/sanqin888/sanqinMVP/pull/3140) / [CI #8012](https://github.com/sanqin888/sanqinMVP/actions/runs/52064199423) SUCCESS，squash 合并 dev `37289de10bd21f3c5d23c937bbeac5f043434fe2`。P4-B 从该基线建立 `feat/runtime-r4-p4b-nginx-evidence`，在同 Runtime/Ops owner 内接入固定 systemd/ps 与 /proc PID+startTicks/bootId/manager 代际，reload 前后 create-only 回执、120s drain 验收及实时复核；按 R3 固定隔离 Origin/Public 各 16 HTTPS+3 HTTP、后端三 readiness，复业仅三 HTTPS GET/端、实际日志 nonce 对应与 Mac 公网 receipt 候选。缺失/过期/漂移/未知拒绝；无自动重试 reload 或 POST。P4-C 仍须独立认证原 Origin leaf pin 与 Mac exchange、保护原件、实际 log 元数据及固定 Root/Mac 入口，统一真实集成验收；P4-B 不是已获准的现场工具。新增 synthetic 回归，MCP 本地未执行；PR #3141 修复测试目录 fixture 后 CI #8015 SUCCESS，已合并 dev `2ea2efe4f38e50d6f5bdea1ddd885a686a58875b`。无正式安装器、固定交付成员、sudoers、依赖清单、DB 变化；LIVE_MUTATION_ENABLED=False、G5 NOT RUN、正式 D4/Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO。 详 [R4-P4-B 证据与接口合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-A 独立代际回执（已合并 dev / CI #8012 SUCCESS）

D8 PR #3139 / CI #8010 SUCCESS 已合并 dev `cb80081180e8a0606f0c3d370534455c959c7e9b`。用户授权 P4-A：在既有 Runtime/Ops 内实现 Clover 原始签名 baseline、独立 create-only 同轮次回执链、固定 ID stop/start 前后读回和新代际只读校验；原 Protection 与四业务容器 pin 不变，缺 ACK/漂移/重放拒绝。旧 VM witness 缺新字段拒绝；P4-C 签名原件生产者/信任与入口仍待，P4-B Worker/Origin/Public 未接线。共享纯身份类型保持原导入兼容，不增加循环依赖。回归测试已编写，MCP 本地未运行；PR #3140 最终 head `becbe90be0ad8d2405dfb62b8ce8fb4ad5f01d70` / CI #8012 SUCCESS，已合并 dev `37289de10bd21f3c5d23c937bbeac5f043434fe2`。正式 installer、固定 5/17+Manifest/9/3/32/15 交付成员、sudoers、依赖/DB 不变；LIVE_MUTATION_ENABLED=False，G5 NOT RUN、正式 D4/Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO。 详 [R4-P4-A 交接合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P3-D8 原语验收及安全退出约束（本地待审）

D4-E/D5/D6/D7 私有 Lab 原语和故障注入已运行，D8 复核上传的 296 个原始文件；Nginx 两站点完整字节/恢复、三份 Docker inspect 同 ID/新 StartedAt、systemd 与双锁、部分切换/无效配置/模拟回执丢失均取得非生产证据。D8 加强 lab-only 三原件校验、P2 顺序/异常链接/单次 exit/完成时排空条件，回归测试已编写，尚未运行新 CI。真实正式 Adapter 未接线，原 LivePins 仍拒绝新代际，需单独审阅授权持久交接；不解锁 LIVE_MUTATION_ENABLED=False、不新增正式成员/sudoers/依赖/DB 迁移，G5 NOT RUN、D4 正式恢复及 Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO。 详 [D8 实验原始证据及边界](../runbooks/Runtime-R4-P3C-真实原语独立验证计划-20261226.md)。不改变正式交付合同和 5/17+Manifest/9/3/32/15 成员。

## 2026-12-26 — R4-P3-C 非生产 Nginx/Clover 原语证据合同（本地待审）

P3-A/B 经 PR #3137，CI #8006 全绿已合并 `dev`，仅证明离线状态机与接口测试，并非现场准入。P3-C 在同 Runtime/Ops 私有 Owner 内新增**只读内存实验数据核对**：原始完整 `nginx -T` 前后配置段路径集合/遍历顺序、API/Web 两份 site 精确候选内容及未改变的其余 Nginx 区段；Docker Clover 原 ID/镜像/Created/HostConfig/Config/Name、stop old StartedAt/FinishedAt、restart new StartedAt 严格单调验证。所有可见授权位仍 false；不自动转发运行结果到生产 Host、不新增执行入口、无持久化/schema/Kit/Runtime/正式 installer/sudoers/业务合同变化。新测试与真正可丢弃 Linux 实验尚未执行，详 [P3-C 实验计划](../runbooks/Runtime-R4-P3C-真实原语独立验证计划-20261226.md)。保留 G5、D4、Google Drive DB 回读及 PRODUCTION NO-GO 门禁。

## 2026-12-26 — R4-P3-B 有界签名授权与 Linux 写原语（已合并 dev / CI PASS）

P3-B 保留现有 P2/P3A 接口，单向新增 Mac consumed intent、VM protection witness、operator 独立 action approval 三原文精确 digest、nonce、候选 SHA、有效期核验，并另存 create-only 私有授权回执；新增 root-only 同进程双 `flock` 原锁，以及严格 allowlist 的 Linux候选/链接/Nginx/Clover 原语，必须存在 P2 意图回执。`LIVE_MUTATION_ENABLED=False`、公网/Origin/私有 preview/worker drain 权威未接线、Mac/VM 签名信任根未批准或安装，禁止实际生产运行。没有扩展 sudo、信任密钥部署、固定 Kit/Runtime/Mac 工具成员、installer/StopPost、后台任务或数据库，更不升级恢复证明。模拟正负例随后通过 PR #3137 CI #8006 SUCCESS 并合并 dev，真实系统验证仍未执行。G5/D4/Drive DB DEFERRED、PRODUCTION NO-GO。详 [R4-P3-B](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md#r4-p3-b-独立授权绑定与受控写入适配器2026-12-26本地待审)。

## 2026-12-26 — R4-P3-A Live Host 受限只读取证（已合并 dev / CI PASS）

R4-P2 PR #3136 合并 dev `81c857a75aedcc34b7400ad1de5cbdf217c377ae`，CI #8004 SUCCESS。新 `ops/release/sanq_outer_live_probe.py` 只读取精确 Nginx、四业务容器+原 Clover、timer、systemd 失败历史与空闲事务空间，不直接进行写操作；精确 Docker 原代白名单，原 Nginx SHA、manager PID/InvocationID 严格核对。**所有返回值不授予两锁、Source/AWS 操作员认证、Origin/Public tagged probe 或任何安装/维护变更许可**，`guard` 必定拒绝；不是已安装 Live Host Adapter。既有 R4-P2 create-only journal、独立安全退出/UNKNOWN 不重放和正式 installer、5 bootstrap/17 Runtime+Manifest/9 helper/3 drop-in/32 Kit/15 Mac、sudo 授权及所有 G5/D4/DB defer 门禁均不变。后续独立 Root/Mac 可信授权与写入 adapter 及真实 Nginx/systemd/Docker Lab 验证是 NO-GO 剩余项。MCP workspace 没有本地执行权限，配套离线测试之后已通过 PR #3137 CI #8006；真实系统验证仍未执行。

## 2026-12-26 — R4-P2 外围隔离/安全退出隔离模块（已合并 dev / CI PASS）

依据 2026-12-23 R3 候选同名拒绝，本批在 ops/release 新增不带执行入口的外部隔离状态机与离线测试：候选按完整 24-hex round ID 区分，不覆盖历史文件；私有 Nginx preview 必须先于 live 链接切换；操作 intent/ack 单次持久化，UNKNOWN 不重放；独立 exit review/审批绑定后才能将准确原链接和 Clover 恢复。**该模块不是正式 installer 或 StopPost 的改动，也不加入现有五 bootstrap、17+Manifest、九 helper、三 drop-in、32 Kit、十五 Mac 文件，不增加 sudo/正式发布权限。** 生产 Host adapter、独立身份与 Mac/VM 绑定、真实隔离 fixture、Origin/Public 仍待单独审阅/授权。MCP workspace 未执行测试；PR #3136 的最终 CI #8004 已 SUCCESS、合并 dev，仍不能以此晋级 main 或生产。既有两锁、原代、完整备份、初装门禁、G5/D4、Drive DB deferred、restoreProven=false 及 NO-GO 不变。详 [R4-P2 组件合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。


## 2026-12-20 UTC — Runtime R6-E5-F10-B2 Docker stop 回执修复（本地待审）

F10-B1 [PR #3134](https://github.com/sanqin888/sanqinMVP/pull/3134) head `a7e4f6344d03be878aac64c70a02fe909ee61d6d`，[标准 CI #7997](https://github.com/sanqin888/sanqinMVP/actions/runs/50651582930) SUCCESS；[真实隔离 lab](https://github.com/sanqin888/sanqinMVP/actions/runs/50651583057) 三组 FAILURE。Docker client/server 28.0.4 / API 1.48、systemd 249.11-0ubuntu3.23、CPython 3.10.12；真实 `stop --time 30` rc0、stderr 空、stdout 为弃用警告加完整 ID，严格回执拒绝。 F10-B2 只修改 bootstrap installer 固定 saved-ID argv 为 `stop -t 30`（[Docker 28 弃用说明](https://docs.docker.com/engine/deprecated/#--time-option-on-docker-stop-and-docker-restart)，旧 CLI `--time` 与新 CLI `--timeout` 共享 `-t`）；不采用动态探测、重试、容错过滤，不改变 30s grace / 45s client、两锁、原代、DB 禁入、stdout 精确回执、任何 gate/权限/交付成员。更新固定 argv、有效 proof 拒绝非规范 argv、实际警告仍拒绝的回归。 固定五独立 bootstrap、17 Runtime+Manifest、9 helpers、3 drop-ins、32 kit、15 Mac 源及旧 Runtime 两许可差异集合不变；installer 字节需新来源独立认证。仅确认合成真实原语所复现的合同失败机制，历史生产原始 CLI stdout 与版本缺失，不能断言唯一事故根因。MCP 未运行测试，候选未推送，原三组 lab 判据与标准 CI 均不变，须最终 head 全绿；原 Attempt 禁止重交、G5 未验、D4 deferred、restoreProven=false、PRODUCTION_NO-GO；NO MIGRATION REQUIRED。 详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-20 UTC — Runtime R6-E5-F10-B1 隔离冻结复现实验（历史本地候选；实际远端结果见上节）

F10-A [PR #3133](https://github.com/sanqin888/sanqinMVP/pull/3133) 最终 head `0b234bf63bb310ae6d177ff8bcfeed31f807a9a3`，[CI #7995](https://github.com/sanqin888/sanqinMVP/actions/runs/50600575327) SUCCESS，squash dev `4b5a37437e5fde240c2f023a816af9417f2a91f6`；独立 dev push [CI #7996](https://github.com/sanqin888/sanqinMVP/actions/runs/50606632403) SUCCESS（两次均 4 成功、6 按范围跳过）。 实验复用现有 `_freeze_saved_installation_writers`、`_installation_writer_command`、`_bounded_host_client`（只将 subprocess cwd 映射到隔离根，旁路记录合成 CLI stdout/stderr/rc）、`_installation_writer_observation` 与 `_contain_failed_installation_task`。固定 synthetic loaded deny gate、真实 PID1 transient service/同 InvocationID 的独立 ExecStopPost、实际两 flock 和合成原件字节/identity 检查；以受限 adapter 替代生产全量 gate/owner/source/retention/originals 采集以及 native journal 发射，仅在实验中记录固定 checkpoint ENTER、事件、真实 CLI 及最终状态，不扩大任何 production allowlist。止于合成结果核验，非正式 Host Preflight/全三 gate/全原件/真实数据库/全首装/G5/restore 证明。无新生产代码、业务/公共合同、Runtime/Kit 交付成员、依赖清单、权限或标准 CI 变更。 仅隔离 runner 的 synthetic root、固定四角色、独立 lab workflow 和 scoped journal 证据；绝不新增正式入口或使用生产凭据/数据。本地未运行，F10_A_MERGED_DEV_CI_VERIFIED / F10_B1_LOCAL_REVIEW，ROOT_CAUSE_UNRESOLVED / PRODUCTION_NO-GO。详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-20 UTC — Runtime R6-E5-F10-A 冻结事故复盘与诊断修复（已合并 dev）

独立 F10 分支只调整 bootstrap installer 的诊断路径，新增固定 role/action/client phase、writer readback 细分检查、WRITER_FREEZE／WRITER_CONTAINMENT／STOP_POST 独立诊断 stage 的 COMMAND_ENTER/COMMAND_ACK（后者仅命令回执，不是冻结证明）、PRIMARY_REJECTED（首次拒绝在 containment 前记录）、COMMAND_UNKNOWN（精确动作未知）及最终不确定拒绝。仍采用单次 root-owned exact IDs、两个锁、原 gate、全 identity/config/mount/restart/policy/state/DB/source/backup 检查；不新增容器目标、Docker 命令、启动/恢复/重提权限，不改 30s stop/45s client、F6 预算、stdout 协议、文件 schemas 或完成 criteria。日志仍是固定非阻塞 journal ≤512B，无原始异常、容器 ID、argv、输出/秘密；诊断失败不是授权。独立 StopPost 继续原有六个精确动作最多各一次，未知回执即使最终观察 stopped 也不转成功。

真实 F8/F9 双合同拒绝原因仍未定位；保护快照不是冻结后 Challenge 或 restore，工具未写、旧 Runtime 18/18、9 helper absent，R1–R4 旧业务恢复。固定五独立 bootstrap、17 Runtime+Manifest、9 helpers、3 drop-ins、32 kit、15 Mac 源及旧 Runtime 两允许差异不扩展；本轮 installer 非 Runtime 17成员，未修改受信白名单。生产 NO-GO，待隔离复现与新源独立认证审查。详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-19 UTC — Runtime R6-E5-F9 正式首装材料重新晋级前收口审查（本地待审）

F8 [PR #3130](https://github.com/sanqin888/sanqinMVP/pull/3130) 最终 head `d49aff3d3df54c40892a36e70f2e515f78b0c3bf`，[CI #7987](https://github.com/sanqin888/sanqinMVP/actions/runs/50501532537) SUCCESS（4 成功、6 按范围跳过），squash dev `657dd3188a0ef29281f2fe42f071a0b5817ebb12`；head 与 squash 的 21 文件补丁一致。实际 ops 日志：Release 默认解释器 1938 项 / 619.878s，真实 CPython3.10.22 1938 项 / 846.400s，Mac CPython3.14.10 Linux 离线 264 项、Runtime 1086 项、C1 CPython3.12.15 412 项均 OK；默认解释器精确补丁版本未打印。独立 dev push [CI #7988](https://github.com/sanqin888/sanqinMVP/actions/runs/50505549575) 初审运行中，远端交付前复核已 SUCCESS（4 成功、6 按范围跳过）；晋级前仍须重新核最新 dev 精确 CI，不得以 PR CI 替代。

当前 main 仍为 F7 `de79704de81935fbf5d8c9505214cd34258ac4b0`；旧 Runtime 已认证 S `a84b72007e6b4e82c981101e56c897355757c0ff` 与目标 dev 的 17×2 独立 Git blob 比对，仅 `ops/release/deploy_release.py` / `ops/release/release_contract.py` 不同，15 相同。五独立 bootstrap、17 Runtime + 生成 Manifest、9 helpers、3 drop-ins、32 Kit（27 源文件 + 原归档 + 3 drop-ins + delivery.json），安装工具树 27 成员不变；Kit bootstrapCount=1 不替代独立五源认证。15 个 Mac live client 同一新来源复核，不以旧包或额外离线工具代替。旧 Runtime 原始 sealed tar.gz/proof 仍可取得（Actions 工件到期 2027-01-06T15:33:33Z），ZIP transport digest 不等于内部归档 seal；旧归档可以作为重新认证的 current 输入，旧目标 Kit/RID/Attempt/Challenge 不可复用。

F8 真实 CI 支持纳秒解析和前置拒绝合同，并不证明真机冻结、写入、恢复或期限内完成。重新晋级后必须独立取得新 main 全必需 CI、双 seal、独立五源、Kit/RID、新 Attempt 与全 Host Preflight；旧 bootstrap 原件在锁内独立保全、active bootstrap root 仅新 S；新窗另批授权。原 App 后台启动及运行中自然写入必须重新核查真实配置和候选，F7 Session 单轮许可及 Drive 额外读回豁免不得自动沿用。不能证明无未授权写入或另获精确许可则不准 START。独立保护快照与冻结后 Challenge 快照须分开；独立操作员见证、Mac durable Offhost ACK 及 VM 复核在工具写入前，G5、独立复业及恢复证明均非本次审阅结果。详 [FI-MAC-1B9 §0T.10](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

F8_MERGED_DEV_PR_CI_VERIFIED / F9_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab 前置豁免非 PASS，G5_FORMAL_E2E_NOT_RUN，D4 deferred，restoreProven=false。

## 2026-12-19 UTC — Runtime R6-E5-F7 现场失败及安全退出 / F8 时间精度修复（历史本地审阅；实际远端核验见上节）

F7 已形成正式 main `de79704de81935fbf5d8c9505214cd34258ac4b0`（[PR #3129](https://github.com/sanqin888/sanqinMVP/pull/3129)，[CI #7986](https://github.com/sanqin888/sanqinMVP/actions/runs/50434491158)，[publish #23](https://github.com/sanqin888/sanqinMVP/actions/runs/50438374047)）；独立材料核验、Retain、新鲜 Host Preflight 113s 均通过，实际首装单次任务在 SAVED_WRITERS/ORIGINAL_RECORD 拒绝，StopPost INTENT_MARKER_ONLY 拒绝，未进入冻结、冻结后快照、离机 ACK 或工具写入；已独立安全退出及恢复原系统（详 [FI-MAC-1B9 §0T.9](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)），旧 Runtime 18/18、10 新文件 absent、四容器原代、历史材料 32/32。F7_FAILED / TECHNICAL_SAFE_EXIT / ORIGINAL_SERVICE_RESTORED，非首装成功。

F8 合同：Docker StartedAt 只接受严格 UTC Z、整秒或 1–9 位分秒、有效日历；精确比较（UTC 整秒、整数纳秒）且原始字符串/规范 JSON/摘要不改写。共用原 writer 行验证在两锁下只读 Docker baseline 与持久化均执行；畸形首先阻断独立预检及正式初段，在 intent/marker/gate 前拒绝，不能免除后续复核。其余已有 RFC3339 微秒合同保留 0–6 位及各自 UTC/offset 限制，仅临时解析输入右补零，拒绝未知偏移/非法日期等；Mac 独立原件离线审核按真实瞬间排序、原字节摘要不变。六 production source 文件（含 bootstrap/Runtime 共享 release_contract、installer、既有 helper deployment_plan 与 Mac 三文件）修改；五独立 bootstrap/17+Manifest/9 helper/3 drop-in/32 kit 不变，现有两许可 Runtime 差异集合不扩大。F6 阶段期限/权限/单次提交/冻结后 Challenge/G5/恢复门禁不变。F8 回归已编写、未运行；需新精确最终 CI（默认与真实 CPython3.10、Mac3.14、Runtime/C1）、独立新 main CI/双 seal/Kit/RID/Attempt、全新现场准入。F8_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab WAIVED 非 PASS，G5_NOT_RUN、D4 deferred、restoreProven=false；NO MIGRATION REQUIRED。

## 2026-12-18 UTC — Runtime R6-E5-F7 正式首装材料晋级前收口审查（历史审阅；正式实测见上节）

F6 [PR #3127](https://github.com/sanqin888/sanqinMVP/pull/3127) 最终 head `ffccd7aee24758064ecc39fbedc13c247f54b53a` / [CI #7979](https://github.com/sanqin888/sanqinMVP/actions/runs/50377340772) SUCCESS（4 成功、6 按范围跳过），squash dev `b9f6d2923e72ac97ea9b877c53785bdae507ee17`。实际日志 Release 默认 Python 与 CPython3.10.22 各1928 tests OK，Mac3.14.10 262、Runtime1086、C1 3.12.15 412 tests OK；非现场容量验收。 本节明确当前正常时间合同优先于下文历史300s描述：独立只读 Host Preflight 仍300s，正式初段600s、工具固定900s含27项及末尾复核、每项≤300s且不超过阶段/全任务余量；run 入口7200s总限额、manager≤30s、其他正常阶段300s、两次人工各≤1800s受总余量约束；systemd Start7200/StopPost900、Mac10000、人工窗口、所有身份/原件/复核/单次授权及独立 containment/StopPost 不变。同步调用迟到无法保证撤销，保留部分/未知原件，拒绝后续正常操作。F7 源码互核五独立 bootstrap、17 Runtime+canonical Manifest、9 helper、3 drop-in、32 kit 不变；逐 17×2 Git blob 仅两允许的旧 Runtime→dev 差异。新 main 独立全部 CI/双 seal、正式 archive/Kit/RID、独立 Host Preflight、另批保护快照/权限/停写准入、新单次 Attempt、冻结后 Challenge/独立见证/离机 ACK、真实完成证据/G5/独立恢复业务全部仍待证；不降低原门禁，不替代现场容量或恢复证明。F7_LOCAL_REVIEW / PROMOTION_AUTH_PENDING / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab WAIVED 非 PASS，G5_FORMAL_E2E_NOT_RUN、D4 deferred、restoreProven=false。 [FI-MAC-1B9 §0T.8](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。仅文档更新，未推送。

## 2026-12-17 UTC — R6-H6-3 CLOSED / R6-H6-4 DEADLINE BLOCKED / R6-I 本地候选

R6-H PR #3118 CI #7957 SUCCESS，正式 S 3f75fabc / CI #7962 / publish #21 双 seal、Mac/VM 材料 RID 81e29e8f… Retain 与六组24文件独立读回通过。独立预检第三轮最终复核在 MIGRATIONS 超时，前两轮完整 Snapshot 与内存 Recovery Capture 已通过；现场诊断346.85s / 1270 GET / 334.47s 网络。用户批准 R6-I：release_contract.py 同 owner 任务内精确 Git Blob 认证复用（2048对象/32MiB/单2MiB）、每次消费者身份与摘要校验仍执行，动态 Commit/Tree/CI/Seal/lineage/host/DB 原样新鲜复核。既有各阶段300s 与日常1800s 内 fetch 前后及 quota 约束、HTTP timeout 取剩余与15s较小值；不改变 systemd 或快照等待，不将正常预算传给事故清理。独立预检交互 stderr 有界固定进度、stdout/原件/权限/CLI/交付清单不变。离线容量及负例已编写未执行，完整预检/R6-E/G5 尚未验收，PRODUCTION-NO-GO。详见 [FI-MAC-1B9 §0S](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-14 UTC — R6-G3 CLOSED / R6-G4 MIGRATIONS BLOCKED / R6-H 本地候选

R6-F 已合并 PR #3116 / CI #7951；正式 S 13f69976、CI #7956/publish #20 双 seal、Mac/VM 材料及 RID ec85b53d… Retain/读回通过，五组历史原件保留。R6-G4 越过 SYSTEMD，两个遗留 sounds 目录 0775 违反既有合同，经操作者规范为 0755 后越过 FILESYSTEM/PREREQUISITES/APPLICATION_BINDING，于 MIGRATIONS 阻断。204 applied / 1 rolled-back，两个历史 checksum 的原始/修改/修正 Git 对象与生产记录匹配，独立 pg_catalog 核相关结构收敛。用户批准 R6-H：release_contract.py 单一精确历史兼容 owner，首装/正常 PLAN/rollback current inventory 同规则；仅两组固定原始 checksum→准确修改版 blob+SHA256+长度且准确修正 applied 允许，使用时核三 Git blob 原字节，不归一化 history；其余严格相等、无 pending 首装、正常 SQL 审批、rollback 前缀/独立批准、fresh 原件核验与 Recovery 原历史摘要不变。五 bootstrap/九 helper/17+Manifest/32 kit、CLI/权限/协议/schema/时间额度门槛保持，无迁移。离线测试已编写未执行，实际完整 preflight、R6-E/G5 未验/未授权，PRODUCTION-NO-GO。详见 [FI-MAC-1B9 §0R](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-14 UTC — R6-D2 CLOSED / R6-D3 BLOCKED / R6-F 本地候选

真实 R6 S=a2257fe7… / RID=2fc53226… 的 Retain 与独立读回 PASS、历史 Retention 12/12 保留；独立 Host Preflight 到 SYSTEMD 阻断（无事务/Attempt/维护）。Jammy 249 的 docker.socket active/running 与两 service 三个空 Exec 数组省略（--all 仍省略）确认。R6-F 同 owner 共用 R5-A typed-empty 证明规则及 Host 解析器：仅固定两个 service、三个 Hook 的准确对象/类型/空数组/原 show 读回补证，Socket 仅两种 active 子状态且 target 准确，门禁真实非空 Hook 不变。Recovery 原命令及输出保留在既有 v1 commands，新增窄只读 D-Bus 证据按序离线重放、不查询当前主机；旧完整原件保持可读。无需新增交付成员、权限、CLI、外部协议或 schema 字段。真实 Host 两对象及 6/6 typed-empty 查询已通过操作者只读取证；扩展历史兼容修复全调用链审计及 AWS/Compose/Jammy 组合回归已编写，CI、完整 D3 尚未验证，禁止覆盖旧正式材料，R6-E 未授权、G5 未验、restoreProven=false、PRODUCTION_NO-GO。详见 [FI-MAC-1B9 §0Q](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0q-2026-12-14-utc--r6-d-现场证据--r6-f-systemd-249-共享兼容修复)。

## 2026-12-14 UTC — R6-A MERGED / R6-B/C 独立只读预检候选

R6-A PR #3113 CI #7941 SUCCESS，合并 dev@1ecb4dbc；不等于生产复验。R6-B 同 owner 将明确事务 namespace absent 且 maintenance empty 的早期 cleanup 阻断细分为 ORIGINALS_ABSENT/CONTRACT_REJECTED，仍非零、无写入/containment 成功推断；未知/部分原件与原同代 containment 保持。经用户批准 R6-C 增加独立 root `installation-host-preflight --source-sha S --retention-id RID`，stdin 为原 canonical target 文件，不新增 sudoers/Mac 协议/权限/交付件；沿用固定 Bootstrap/正式 seal/retained/双锁/既有观察期限，复用完整观察链及 intent 前内存 recovery capture，最终基线/历史原件/namespace/来源与 API budget 复核。固定摘要不回显私有原件，不创建事务/marker/attempt/快照/持久恢复包或启动 manager；READONLY_HOST_PREFLIGHT_OBSERVED 不授予安装权，正式安装 fresh recheck 保持。R6-B/C 本地待审，测试已编写未运行，R6-D 新正式 S/Kit/RID 后现场预检尚未执行，G5 未验、restoreProven=false、PRODUCTION-NO-GO。详见 [FI-MAC-1B9 §0P](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0p-2026-12-14-utc--r6-a-合并--r6-bc-只读预检候选)。

## 2026-12-14 UTC — R5 生产 Docker 合同事故 / R6-A 本地修复

R5 S=5e3a52f7 / RID=04c2e9c2… 正式任务通过初始 manager context/target exchange，HOST_PREFLIGHT/DOCKER 拒绝；未进入安装事务、冻结、快照或工具写入，StopPost ORIGINALS IO_ERROR。独立 Root 复现旧 L1711，真实 Compose 5.0.2 展开七个 null 字段、Docker 29.2.1 实际值匹配镜像默认值，worker 显式 command 匹配；原算法1/8，继承语义8/8。安全退出技术回执通过（四容器不变、18/18、撤权、原 Nginx/Clover/APT、双锁、公网健康/首页）；人工业务确认待补，历史失败身份不重交。R6-A 同 owner 最小修复缺键/null 继承，显式数组包括空列表严格比较，非 null entrypoint 且 command 缺省/null 需独立审阅、不推断默认 CMD；不放宽其他检查、权限/交付/事务/协议不变。离线回归已编写未运行。R6-B early cleanup 审阅、R6-C/D 完整独立只读预检前置方案待实施/批准；不以单项修复替代全部 Host Preflight。新 S/Kit/RID 与发布、现场独立授权仍必需，G5 未验、restoreProven=false、PRODUCTION_NO-GO。详见 [FI-MAC-1B9 §0O](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-12 UTC — R5-C1 现场验收及生产首用顺序（本地待审）

R5-A/B 已合并 dev@a010adb3，CI #7931/#7933 SUCCESS；真实 G3 Lab run/cleanup 初次 Manager Context/空材料拒绝/Journal scoped PASS。用户明确批准取消完整 Lab 首装前置，将完整首装及 G5 后置于生产非营业维护窗口，接受停业与恢复风险。只改变验收地点与先后，不改变本合同的工具集合、来源、两锁、权限、事务/失败语义和时间预算；不视为生产执行授权。G5 需在 installer 恢复原应用/策略、清 marker 后仍有独立业务控制，真实 plan/status/show-plan/logs 通过后才单独审批恢复营业。不执行 apply/rollback 或应用迁移来凑验收。完整 Lab 首装 WAIVED 非 PASS，D4 全量隔离/恢复 deferred、restoreProven=false、PRODUCTION_NO-GO。新正式 S/Kit/RID/Attempt、新保护快照和冻结后 challenge、独立 AWS 见证/离机原件、准确 sudoers 与一次提交审批均保持。详见 [FI-MAC-1B9 §0N](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0n-2026-12-12-utc--r5-c1-验收与-r5-d-生产首用决议)；本节覆盖下文历史顺序。

## 2026-12-10 UTC — Unified GitHub API Authentication & Rate-Limit Readiness（本地待审）

正式 S 89439bcf 双端 systemd 真实响应复验通过；W1 快照 Sanq-AWS-FI-89439bcf-pre-20261210 available，旧 Bootstrap/Retention 经单独授权清理，新 Bootstrap 五源绑定、正式 Retain RID 296144ae…在临时只读 PAT 下成功。无安装提交/Writer Freeze；旧 S 的匿名 API 403/remaining=0 与独立 systemd run/cleanup 不继承 Shell token 暴露全生命周期风险。用户批准 VM 长期保存仓库专用只读 Fine-grained PAT。现有 release_contract.py 为统一 owner：仅固定 Linux /opt/sanq/runtime 与 /opt/sanq/install-bootstrap/<S> 源的 GET 使用 root 私有 /etc/sanq-runtime-auth/github-token（0700目录/0600单链接普通文件、固定 FD/NOFOLLOW/元数据重验、拒绝重定向/跨仓/写入/环境及匿名回退）。Mac/CI 本地 GITHUB_TOKEN 和可信 Actions seal 写入保持原义；不使用 MCP 或 GHCR 凭据。Root 只读 api-preflight、正式 retain/submit、安装 intent 前与日常发布/回滚 arm 前检查实际 core 剩余额度（首装3000、日常1000为保守准入线，非预约或实测上界）；清理与只读本地 status/logs 不新增额度门槛。保持既有 fresh source/CI/seal 核验、双锁/状态/失败保持/1800s、17+Manifest、九helper、五bootstrap、三dropin、精确 sudo/systemd argv/环境集合，不引入第三方依赖或持久事务 schema。真实凭据由用户后续独立落盘，不进 Kit/逻辑恢复归档/日常配置备份；整机快照会包含它，须限制访问、轮换/撤销及恢复后重验。详见 [FI-GitHub API 0J](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0j-2026-12-10-utc--fi-github-api-readiness)。源码与离线测试候选待 CI；新 main S/双 seal/独立五源/Kit/RID/现场凭据验收后方可继续首装。当前 89439bcf 保持惰性已保留，不复用提交，不自动删除。

## 2026-12-09 — FI-Systemd Compatibility 双端最小修复（本地待审）

旧正式 S 38d09fa2 的生产首装在 D3-C-P3C 只读 Status 阶段受阻：Ubuntu 22.04 对 not-found unit 即使加 --all，Mac 仅返回9/11字段、VM 34/41字段；SSH RC=0，旧 parser 拒绝。用户批准新 Runtime S 与双端最小修复，网站保持维护。仅 Mac Status 与 VM 历史 Evidence-query 对明确 not-found/inactive/dead/Transient=no/空 Type 和 InvocationID 接受经取证的 service 属性缺失或显式空值；loaded 仍要求全部字段及原 argv 校验，活动 task context、原始 manager 字节比较、双锁/事务/证据/1800s/固定交付清单不变。无新依赖或协议版本。未执行测试或 CI（MCP-workspace 无执行权限），生产 NO-GO；须 CI、用户晋级新 main 与封存、新 Kit/Retention/bootstrap/grants 独立重审，禁止覆盖旧材料。详见 [FI-Systemd 0I](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0i-2026-12-09--fi-systemd-compatibility)。

## 2026-12-08 — B1-S3 / S4-1 / S4-2 准备完成，等待非营业窗口

准确 main S `38d09fa2f072a1cf4087e6bc312f05a9bcdfb422` 已经全量 CI #7908、publish #14 与双 seal；操作者 Mac PACK/VERIFY/PLAN 均通过，Kit SHA256 `870f2d486b0a2e2c9b33b6a3100d64d82deac52659a210124714c132e0a968c0`，17成员仅许可的两个 release 文件变化，仍需 host recheck，尚未 retain。生产 S4-1 实际 sudo/cloud-init/密码/SSH pin 与来源策略观察完成（快照详情及救援门禁延期），S4-2 仅 root 私有目录原件/候选封存，11/12 文件、完整 visudo/合并通过，无生效配置变更。最新清单 SHA256 `21411987668bedbc6b14720e8eb4b5be0422ddc95145131d6bc494759d2a73cf`。用户指定维护窗口前不新建快照；窗口内先预检、另批手动生产整机快照并核可用来源，再分别审批 S4-3 权限切换、S4-4 bootstrap/retain、S4-5 精确授权。预切换快照不替代首装冻结后实时快照；后置 G5 业务控制及独立审批仍必需。**PRODUCTION NO-GO / 不改变安装合同或权限边界**。详见 [最新 0H 现场回执及维护窗口交接](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0h-2026-12-08--正式材料验收权限候选封存及维护窗口交接)。

## 2026-12-07 — FI-MAC-1B9D3-B1 正式发布与安装材料状态（本地审阅）

[PR #3099](https://github.com/sanqin888/sanqinMVP/pull/3099) head `318367ffcebf565551a3b7e76f345abec4528837` 经 [CI #7903](https://github.com/sanqin888/sanqinMVP/actions/runs/47884987718) SUCCESS（6成功/4按范围跳过；Mac 3.14.10、Release、3.10、Runtime Layout、C1 3.12.15均成功），无 CI 修复，用户合并 dev `3604ac05719174177432afd8e9dc00f0fb9153ec`（push CI #7904 SUCCESS）。 用户已晋级 main@38d09fa2（PR #3100），初次未观察到 main push CI；远端交付前已观察到原 SHA push CI #7908 运行中，publish 与双 seal 尚未形成，故不能作为 S；旧 a84b7200 封存归档原件待取得与验证。按现行全量 main push CI→同 SHA 双 seal→独立五 bootstrap→32成员惰性 kit→17成员原件差异→另批 retain/sudoers 顺序准备，不用 dev/PR 成功替代正式封存。仅文档，不改安装合同或执行入口。详见 [B1-S3 清单](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-07 — FI-MAC-1B9D3-B1-R1 历史状态受限兼容（源码 CI 已通过）

B1-R1 同 owner 精确读取历史 active state（当前/前一全SHA、原UTC时间、原 reason 固定），原件不变；只安装配置与 rollback review 接受；状态读取 +00:00/Z，与实际 writer 一致，其他时间合同不变；新 finalize/status 完成仍 canonical。PR #3099 CI #7903 SUCCESS，未安装。五bootstrap/九helper/三永久模板/17集合及250/300 guard不变。详见 [B1-R1](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-07 — FI-MAC-1B9D3-B1-S2 生产现场回执（本地审阅）

B1-S2 应用状态回执 current 与 .env 匹配，但历史 reason=readiness-verified-after-startup-race 被严格安装/rollback review 拒绝。待历史取证及用户批准的窄方案，不修改原状态或 guard。

B1-S2 真实 Runtime source a84b7200、17/17摘要/长度/权限报告匹配，正式旧归档 seal 可用但未验原字节；外部备份4件匹配、近7日成功，非恢复证明。新事务空间未建，生产 broad NOPASSWD:ALL 阻断，应用状态窄核查待补。

## 2026-12-07 — FI-MAC-1B9D3-B1-S2 生产只读取证（现场待补）

B1-S2 MCP 只读资源/应用和迁移记录已取证；实际 Manifest/17成员、外部备份、权限/锁仍待现场核查；不以 GitHub 404 认定现场缺失。未改安装合同或源码。

## 2026-12-07 — FI-MAC-1B9D3-B1-S1 正式发布基线审计（本地待审）

B1-S1 已核两个旧 main 发布双 seal 和 artifact 未过期；现役应用 ff5be8d5 非实际 Runtime source 证明。main d3a896f3 与 dev b02e43c8 分叉（157/1），dev push CI #7902 SUCCESS，准确新 main S 尚无；保持用户晋级权，真实旧/新17字节与 lineage 审阅、250/300 guard 不变。详见 [B1-S1](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-07 — FI-MAC-1B9D3-B2-S1 现场容量级计时回执（本地审阅）

G3 Lab 操作者 Root 人工创建计时349s、独立 sanq-operator 只读回执匹配、Mac 三份原件摘要核查 OK/95s；分段合计444s/1800s，容量级计时 CLOSED，保持原等待合同。未证明完整生产流程、人工审核在95s内、最小权限或恢复；B1/生产 NO-GO。

## 2026-12-07 — FI-MAC-1B9D3-B2-S1 快照计时准入（历史候选，计时已关闭）

PR #3098 / CI #7901 SUCCESS / dev@b02e43c8；R1 源码兼容阶段关闭。B2-S1 仅审 Lab 精确 ARN/独立创建身份/MFA/UTC 限时授权、一次快照计时与撤销方案，保留原 sanq-operator 只读及 1800 秒合同。待身份、窗口、费用授权，未实施 IAM 或 AWS 操作；生产 NO-GO。详见 [B2-S1](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-07 — FI-MAC-1B9D3-B2-R1 真实 AWS 字段受限兼容（历史记录，PR #3098 已合并）

用户批准受限真实 AWS disk 形态兼容。四模块五处校验统一语义：缺 isAttached 时仅接受明确 attached/同实例 attachedTo，显式错误和矛盾拒绝；原 boolean 路径保留。Mac 同 owner 复用 observer predicate，VM 镜像纯 predicate 保持五 bootstrap、九 helper 与原权限/时间/原件合同；11 个新增离线测试方法，未跑 CI。真实旧快照附加字段与 UTC offset 无需改 snapshot 合同；不作为新快照证据。详见 [B2-R1](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-07 — FI-MAC-1B9D3-B 现场准入准备（待审阅）

D3-A PR #3097 / CI #7899 SUCCESS / dev@04cff183。D3-B 已完成本地现场准入计划，B0 Mac 无连接预检已获 2026-12-07 真机操作者成功回执（dev@04cff183，Python 3.14.10，新增入口 help 成功）；待验：精确 main 发布材料、独立 sudoers 候选及撤销、独立受限 AWS 创建身份与 60 GB Lab 计时、真实全链时限；现有 1800 秒及 VM 合同不变。2026-12-07 用户明确批准方案 B：G5 真实 plan/status 后置至生产首次安装后、恢复营业/正常发布前，完整隔离/恢复实演仍 DEFERRED。现有 installer 成功路径会启动原应用、恢复策略及清 marker，独立营业/外部写入控制须先核实，不假定原冻结持续。B1 只读观察 main d3a896f3、应用镜像 ff5be8d5、dev 04cff183 不同，待精确新 main 封存与 root 材料；B2 已获 Lab/生产 ARN 与单盘 60 GB 回执；实际 isAttached 缺席导致 Mac/VM 严格校验阻断，待 B2-R1 受限兼容合同授权，创建身份与限时权限仍待批准。详见 [D3-B §0G](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。无现场操作，生产 NO-GO。

## 2026-12-07 — FI-MAC-1B9D3-A 本地实现（历史记录，PR #3097 已合并）

D3-A 已按授权本地实现独立 Mac `sanq-install-manual.sh submit-manual`，固定隔离模块清单/共享 transport、START 后固定 home retention slot create-only 耐久保存、SSH agent 后/launch 前复核、同轮 exit + 独立 v2 root evidence 只读核对。旧只读与日常更新入口、VM 安装器、双锁/事务空间/等待限制不变；无新 VM helper 或第三方依赖。新公开入口是活动操作能力，不是现场授权；未运行 CI 或实际 SSH/AWS/VM/生产，D3-B/C 独立待验。详见 [D3-A 实现](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9D3 公共入口及现场准入预审（历史设计记录）

D2 PR #3096 / CI #7897 SUCCESS / dev@443f4906；尚无真机验收。D3-A 推荐独立 Mac `sanq-install-manual.sh` / `submit-manual`、固定隔离 sibling 模块加载、固定私有 create-only attempt 原件及非权威结果核对，保留旧只读入口与认证路径；均待公开权限合同授权。D3-B/C 精确 sudoers/IAM、真实快照时间、Mac 与完整非生产 Runtime/G5 E2E 仍需另批现场授权。原 VM Manifest、双锁、1800 秒/帧预算、生产 NO-GO 不变。详见 [D3 审计](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9D2 本地实施（历史本地记录，PR #3096 已合并）

D2 源码已按用户明确授权本地实施。独立精确 manual submit/run/cleanup，复用原 unit/事务空间/双锁/安装 owner；原件 v2 mode 绑定、历史与 stop-post 同代校验，旧 v1 与原认证 grant 不扩大。Mac 私有 peer、同一帧截止与写前原件复核已接线；公开 submit 禁用，候选 sudoers 未安装。未执行 CI/Live/AWS/生产。参见 [D2 实施](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9D2 活动准入预审（历史设计记录）

PR #3095 / CI #7895 SUCCESS / dev@f736d335。D2 推荐独立精确 VM manual submit/run/cleanup 操作身份，复用原 unit/namespace/双锁和安装 owner，旧三 verb 及 sudoers 不扩大；mode 贯穿 manager context、task-originals v2、stop-post、只读历史，旧 v1 兼容。Mac 私有人工 peer 共享每帧绝对 deadline（含前轮写入/VM 准备的保守预算），VM 1800 秒权威、64/32 KiB 不变；禁止自动重交和未知任务清理。该方案改变实际 root 准入合同，需明确授权才改源码；D3 public submit 与现场权限仍独立。详见 [1B9 实施及审计](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。当前只改文档，Live 禁止，生产 NO-GO。

## 2026-12-05 — FI-MAC-1B9D1 离线操作员流程（原本地记录，PR #3095 已合并）

PR #3094 / CI #7893 SUCCESS / dev@0edd6cdf。新增私有 Mac `sanq_install_manual_operator`：固定三份私有原始 AWS JSON，显式两次摘要确认、原字节 create-only 耐久留存、一次性审批、v2 回复生成与既有 EvidenceReview 验证；在第三帧复核 D1 原件。旧 B/C 行为及 VM 协议、Live 阻断均不改变。离线 constructedAt 非真实 VM receipt，阻塞输入无硬截止，D2 必须另行解决统一真实等待预算并获激活授权。17 个离线测试方法，CI 未运行，生产 NO-GO。详见 [1B9 实施](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9C 双端人工协议（原本地记录，PR #3094 已合并）

用户明确授权 B 类增量扩展；现有认证 v1 不变，人工证据及第三帧 index v2 使用独立 method、批准原件和见证原件/摘要，VM 历史重算绑定已校验 intent，Mac 仅显式离线模式 durable APPROVE 后单向转移，同一目录原件再读回、原始 AWS 字节与精确请求/回复/证据/索引绑定。VM 活调用点在持久化前拒绝新 method/v2；Mac open_live/LiveChannel 也拒绝，未新增激活开关或公开 submit。64 KiB、32 KiB、1800 秒及原安装安全权威不变；VM 不独立认证 AWS 原件或 Mac 耐久，原始 AWS JSON 需另留。新增 18 个离线测试方法，未运行 CI，生产 NO-GO。详见 [1B9 审计及实施](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9C 真实消费者与激活边界（前置审阅）

PR #3093 最终 HEAD `16ee91c6`、CI #7891 SUCCESS、squash `dev@549e7aa9`；1B9B SOURCE/CI VERIFIED，未进行 Mac 真机/生产验证。实查 VM 第二帧接受后可经 offhost/recovery 审阅直接进入工具写入，单独禁用 Mac 公开 submit 不足以阻断新来源准入；且 1B9B 成功 APPROVE 也在 finally 终止原 Review。建议默认拒绝 live 的增量双协议离线合同与单向批准状态，原始 intent 绑定 source/retention、第三帧关联批准原件摘要、保持现有 64 KiB reply 和 1800 秒；不得伪造旧认证值、清除 failed 或重建轮次。实际激活留独立授权；本次只审阅并更新文档，详见 [1B9 审计](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-05 — FI-MAC-1B9B 离线人工决定原件（原本地记录，PR #3093 已合并）

用户明确授权 B 批：独立 `sanq_install_manual_admission.retain_decision` 复核原始见证与三份 AWS JSON，绑定显式 APPROVE/REJECT 和见证摘要，按 installationId 在经确认的 Mac 私有目录 create-only 保存原件；文件/目录 fsync、Darwin F_FULLFSYNC、原字节读回及身份核对后才返回观察结果。复用 offhost 私有文件系统检查而不改变其 ACK 职责。所有尝试消耗本轮 Review；未知文件保留，不覆盖。声明窗口与 challenge+1800 秒取较早截止，本机时钟不可信；无实际 SSH 等待证明。防重仅限同一保留目录，不防删除、克隆或换目录；原始见证/AWS JSON 由调用者另行保留。未接 live/public CLI，未改 VM 协议，CI 未运行，生产 NO-GO。

## 2026-12-05 — FI-MAC-1B9A 人工准入/VM 协议安全差异审计（最新 dev，本地仅文档）

**PR_3092_CI_7889_SUCCESS_MERGED_DEV_9d9d8b45 / FI_MAC_1B9A_DESIGN_ONLY / VM_PROTOCOL_EXTENSION_NOT_AUTHORIZED / NO_LIVE_SUBMIT / PRODUCTION_NO-GO。** 完整回读原 VM `install_minimal_executor.py::_installation_snapshot_content_value`、Mac `sanq_install_evidence.EvidenceReview`、`sanq_install_peer`、`sanq_install_manual_witness` 后确认：VM/Mac 旧证据结构只认 `operator-authenticated-aws-session`/原生 `authenticatedAwsSession=true`，而方案 B 的人工结构观察始终不认证 AWS 来源。不能复用旧字段为人工批准事实，否则突破既有证据真实性合同。拟采用**独立显式人证 method 及审批记录**的双端增量扩展，并保持旧协议原义不变；此行为会修改 VM↔Mac 外部证据合同与原件，需要另行明确授权后才编码。

同样发现 VM/SSH 快照等待 `maxWaitSeconds=1800`（30 分钟），与 FI-MAC-1B8 的最长 1 小时**人工声明窗口**不是同一个时钟/等待合同；人工创建快照并确认 `available` 的流程尚无时长证明，超过 30 分钟须 UNKNOWN/冻结，不允许自动重交。建议先明确 1800 秒保留还是正式审阅可持久暂停/恢复的架构调整。人工一时签字/本机 create-only durable 批准、原 VM 第二帧回复/第三帧 index ACK、精确 sudoers、AWS IAM 快照创建与 G3/G5 实机授权仍须分开审核。详见 [FI-MAC-1B9A 执行协议审计](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。本批未改源码/权限/外部行为，生产继续 NO-GO。


## 2026-12-05 — FI-MAC-1B8 人工见证本地模型实现（仅扩展，不替换原 AWS 来源权威）

**USER_APPROVED_BOUNDED_MANUAL_ATTESTATION_DIRECTION / OFFLINE_MODEL_LOCAL / CI_NOT_RUN / NOT_WIRED_TO_PEER / PRODUCTION_NO-GO。** 用户授权第二条受限人工见证路线后，新增同一 Runtime/Ops 所有者内的 `ops/release/sanq_install_manual_witness.py` 和聚焦离线测试。仅对既有 `frames.Review` 第二帧和 FI-MAC-1B6 不可信 JSON 结构交叉核对，再将人工声明限定到精确 source/retention/installation/challenge/目标实例/快照/原始摘要及不超过一小时的声明窗口、固定 IAM `sanq-operator`。本内存 reviewer 不可复用，拒绝记录同时将当前 Review 标为 failed；输出保留 `awsOriginAuthenticated/manualAttestationAuthorizedForProduction/readyToInstall/canExecute/restoreProven=false`，无任何 VM evidence 回复、离机 ACK 或 sudo/SSH/API 执行。

**安全边界变更的处理：** 用户已选择“程序 AWS 来源认证以有限人工见证替代”的未来准入方向，但**本批只实现受限审核候选**；人工用户/窗口/CloudShell 输出未经独立程序认证，不能复用既有 `operatorVerification.authenticatedAwsSession=true` 冒称程序完成认证，也不自动开放 public `submit`。生产采用 B 的真实安装仍要另外对接具有持久防重、明确人工批准权威与 G3/快照/恢复门禁的协议，并经独立现场写入许可。此阶段是新增/向后兼容的内部原子审核模块，不修改现有协议使用方或部署，12-context 权责不变。详见 [FI-MAC-1B8 人工见证合同](../runbooks/Runtime-FI-MAC-1B8-受限人工见证离线合同-20261205.md)。

## 2026-12-05 — FI-MAC-1B8 CloudShell 查询权限已人工验证，不等于首次安装授权

**STANDALONE_CLOUDSHELL_READ_PASS / AWS_ORIGIN_PROGRAMMATIC_AUTH_UNPROVEN / MANUAL_ADMISSION_NOT_AUTHORIZED / NO_LIVE_SUBMIT / G5_NO-GO。** 用户使用 `sanq-operator`（IAM MFA）在 CloudShell 实际成功查询 STS/两 Lightsail 实例、生产 `Sanq-AWS` 60 GiB 系统盘及准确历史**手动**快照 `Sanq-AWS-1795323254`（`available`，2026-11-22T04:54:23.693Z，`isFromAutoSnapshot=false`，来源生产实例）。这是**CloudShell 只读查询与账号权限现场回执 PASS**，但该旧快照不是更新前冻结后且与新 `challenge` 绑定的保护点，不证明事务恢复内容、API 来源程序认证、自动快照创建权或 VM 安装就绪。

方案 B 最少改动决议不变：不安装本地 CLI、不新增自动 AWS 适配器，也不改变既有 `EvidenceReview`、`sanq_install_peer`、`awsOriginAuthenticated=false` 的保守外部解释。若将人工见证变成允许真实 `submit` 的受信来源，涉及**原安全信任合同变更**：必须事先解释风险/替代方案、限定窗口/来源/快照/责任、事故冻结与可审原件，取得用户单独授权后才能修改；仅输入 `authenticatedAwsSession=true` 不会自动满足独立来源验证。正式 sudoers、生产 IAM 快照创建、首装、G3/G5 等其余门禁不变。完整审计与结果详见 [FI-MAC 方案 B 只读验证和人工准入审阅](../runbooks/Runtime-FI-MAC-1B7-AWS认证来源实施方案评审-20261205.md)。


## 2026-12-05 — FI-MAC-1B7 决议：人工 CloudShell B，开发电脑更新后再审 A

**B_SELECTED_MANUAL_CLOUDSHELL / A_DEFERRED_UNTIL_NEW_DEVELOPMENT_COMPUTER / NO_LOCAL_AWS_CLI / NO_NEW_AWS_ADAPTER / PUBLIC_SUBMIT_DISABLED / PRODUCTION_NO-GO。** 用户在 [FI-MAC-1B7 方案审阅](../runbooks/Runtime-FI-MAC-1B7-AWS认证来源实施方案评审-20261205.md) 后选定最少改动的 B：仅在需要 AWS 人工核验时使用网页版 CloudShell 的预认证 AWS CLI，对固定账号、Lightsail 实例及**本次 challenge 生成的准确手动快照**做人工只读核对；旧 Mac 继续仅使用现有 SSH/Python，不安装/绑定本地 AWS CLI、SDK 或新的 AWS IAM 长期凭据。未来更换开发电脑后再评估方案 A，不默认继续新依赖或 API 接线。

**这不是修改安全权威：** CloudShell 文本/截图拷贝后无法单凭内容证明 AWS API 认证来源，现有 `sanq_install_aws_metadata.compare_metadata` 仍只核结构，`awsOriginAuthenticated=false`、`readyToInstall=false`、`canExecute=false`；真实 `sanq_install_peer.observe_one_session`、`sanq-install.sh submit`、VM root 安装、精确 sudoers 临时授权和任何生产快照/恢复/更新仍未获本次许可。若要让人工见证替代程序来源认证，必须**另行**提出有界人工准入变更及风险/失联/冻结处理供用户授权，不能因选 B 而偷偷放宽原合同。普通应用发布无需本地 CLI；Runtime 本体重大更新仍依既有维护冻结及更新前专用 AWS 快照合同，不因此免除。文档阶段不增加业务模块、依赖或新权威，生产保持 **NO-GO**。


## 2026-12-05 — FI-MAC-1B7 AWS 认证来源路径选择（本地设计，不新增实际权限）

**PR_3091_CI_7887_SUCCESS / MERGED_DEV_f9f2a03c / SOURCE_REVIEW_ONLY / REAL_AWS_AUTH_NOT_RUN / PUBLIC_INSTALL_SUBMIT_DISABLED / PRODUCTION_NO-GO。** 在原 FI-MAC-1B6 离线模型已通过 GitHub CI、合并 dev 之后，继续原 `ops/release` 所有者的来源权限方案审阅。2026-12-05 官方 AWS CLI v2 安装矩阵表明最新版要求 macOS 11+，而此前 G4 回执记录 Mac 是 10.15.8；直接在当前 Mac 接入最新版 CLI 并不可行。推荐选择**支持 AWS CLI 的完整操作者执行环境**，将已认证的即时 STS、Lightsail GetInstance/GetInstanceSnapshot API 响应与唯一 VM challenge、原固定账户/实例绑定，限定单独临时 IAM 只读权限，真实的人工快照创建仍不向验证器授予写权限。CloudShell 可用于预认证会话的**人工审阅**，但复制过来的 JSON 不具来源签名，不可改写现有 `awsOriginAuthenticated=false` 或直接开放 live submit。

该路径引入**外部 AWS API/凭据/执行环境信任边界**，需在代码修改前独立批准：运行位置/CLI/SDK 依赖及 OS，精确 IAM 角色与凭据生命周期、禁 endpoint/CA 覆盖和信息外泄、精确 challenge 请求时序、Mac/SSH credential 隔离、异常/未知状态保持冻结与后续验收。此处**没有**修改现有 VM 双锁、维护门禁、文件 Manifest、CI、权限、快照或公开客户端行为；`sanq_install_peer.snapshot_reply_supplier` 仍不具 AWS 来源认证。完整影响/替代方案见 [FI-MAC-1B7 认证来源审阅](../runbooks/Runtime-FI-MAC-1B7-AWS认证来源实施方案评审-20261205.md)。


## 2026-12-05 — FI-MAC-1B6 AWS 三份元数据离线交叉核查（PR #3091 CI #7887 SUCCESS，合并 dev）

**PR_3091_CI_7887_SUCCESS / MERGED_DEV_f9f2a03c / AWS_ORIGIN_NOT_AUTHENTICATED / PUBLIC_SUBMIT_DISABLED / PRODUCTION_NO-GO。** PR #3090 的 FI-MAC-1B5 三帧私有交接经 CI #7884 SUCCESS 合并 `dev`，但该交接依旧不证明快照 evidence 的 AWS 来源。因此本批仅在原 `ops/release` 增加**无副作用、无 AWS API 调用**的 `sanq_install_aws_metadata.py::compare_metadata`，仅对已进入第二帧（取得随机 challenge 和安装 ID）的 `frames.Review`，分别解析操作者提交的 STS `GetCallerIdentity`、Lightsail `GetInstance`、`GetInstanceSnapshot` 字节，交叉核账号及 ARN、源 VM/唯一系统盘、同 challenge 快照 name/state/fromInstance/zone/size 和输入时序。256 KiB 限制、重复键/非标准数字/错阶段均阻断，仅返回固定有限摘要与来源原字节 SHA-256，且 `awsOriginAuthenticated/operatorSessionAuthenticated/snapshotAvailable/readyToInstall/canExecute/installationComplete/restoreProven=false`。

这些 JSON 字节即使声称来自官方 AWS CLI，**脱离原认证会话后也无法凭文本证明其真实来源**；不把 STS 账号字段、HTTPS 连接的假设、ISO 时间或快照 `available` 字段当认证证明。本批没有 CLI/SDK、凭据读取、网络、签名校验、SSH、sudo、新安装许可或持久原件；既有 `sanq_install_peer` 和正式 `sanq-install.sh` 都不调用此模块，不能推进真实安装。要把真实 AWS 查询纳入公开/私有操作者审批链，必须先定义有可信来源的本机/CloudShell AWS 认证会话与目标绑定，审查对外调用与凭据安全及可替代方案，再单独批准该执行边界。无架构图/九 helper/17+Manifest/原双锁变化；聚焦离线测试已编写但未运行。详见 [FI-MAC AWS 离线元数据交叉核查合同](../runbooks/Runtime-FI-MAC-AWS元数据离线交叉核查-20261205.md)。


## 2026-12-05 — FI-MAC-1B5 私有首次安装操作端三帧交接（本地，非生产）

**OFFLINE_PEER_HANDOFF_LOCAL / PUBLIC_SUBMIT_DISABLED / AWS_ORIGIN_NOT_AUTHENTICATED / MAC_REAL_E2E_NOT_RUN / CI_NOT_RUN / FIRST_INSTALL_NO-GO。** 沿原 `ops/release` owner 新增 `sanq_install_peer.py::observe_one_session`，接受**已经由独立受审调用方打开**的 `sanq_install_live.LiveChannel`，但本模块不打开 SSH、不访问 AWS/凭据、不调用真实 sudo、不创建云快照或公开可执行 CLI。原固定 Mac hostkey profile 与原始目标文件结构复核之后，按唯一通道交接 VM 的 target-request → target 原字节、snapshot-request → 人工提供并由现有 `EvidenceReview` 校验的原始证据回复、index-transfer → 经原 `offhost.retain_index` 的 create-only/fsync/readback ACK；最后只返回现有 `SSH_CHILD_EXIT_ZERO_OBSERVED`，`installationComplete/canExecute/readyToInstall/restoreProven` 恒 false。

**硬边界：** 传入的 `snapshot_reply_supplier` **仅能被现有模型做结构与代次校验，不能证明 AWS API 来源、人工会话和快照实际可用**；**若对其传入真实 LiveChannel，此模块确实会向 SSH 写入回复并推进 root 安装，不是空操作或真正的 dry-run**。所以此私有交接函数现阶段只允许离线假子进程测试，不能供生产提交入口或真实 VM 运行。未来只有独立审计 AWS 响应真实性、非营业窗口批准、精确单次 sudoers 授权、Mac 离机耐久现场回执及真实历史结果查询，才可能另行授权将 `open_live` 接入公开 submit。所有信号/异常/非零返回只冻结本地会话并保持远端 UNKNOWN，不重连、不重交、不清标记、不停止未知 systemd 任务。新增 `test_sanq_deploy_install_peer.py` 纯本地管道测试覆盖三帧绑定、错目标/错证据、无人工确认、已存在文件、错误退出/多余输出；不是实机测试。部署、安全权限和上游 VM 安装合同均不修改。该批从 PR #3089（CI #7881 SUCCESS）合并后的 `dev@841a61c8` 独立重新对齐，仍未获现场执行许可。

## 2026-12-05 — FI-MAC-1B4 单组准确参数 sudoers 候选生成（仅本地，未部署）

**USER_APPROVED_EXACT_ARGV_SUDOERS_DIRECTION / LOCAL_CANDIDATE_SOURCE / CI_NOT_RUN / NO_PR / NO_PRODUCTION_WRITE / PRODUCTION_NO-GO。** 经审阅 G3 cloud-init、现役 Ubuntu 22.04/sudo 1.9.9 约束及 Mac/VM 固定 `installation-submit` 参数合同，用户批准采用**每次独立审阅一组 sourceSha(40 小写 hex)、retentionId(64 小写 hex)、操作用途**的精确 sudoers 规则，而不升级 sudo 或使用通配符/正则。原 `ops/release` 新增纯离线 `sanq_install_sudoers.py`，只渲染 `ubuntu ALL=(root) NOPASSWD: /usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/<source>/ops/release/install_minimal_executor.py <固定指令> --source-sha <source> --retention-id <retention>`；`submit` 与 `evidence` 互斥单条输出，不更改已有受限 VM 安装器、Mac 连接入口、两锁、持久状态或 sudoers。新聚焦测试核绝对路径/精确 argv 与旧活通道一致、拒绝不合法值/重复选项、无宽泛授权。

**权限语义警告：** sudoers 在文件仍有效时**不能机械保证只执行一次**；本阶段的“单次”仅表示单一批准维护窗口中只有准确一组命令/身份，执行限于已审一次性 VM 安装事务合同，结束/事故后由经授权操作者撤销该临时规则并检查备份/全局 sudo 权限未漂移。既有 `_installation_namespace`、唯一事务和 UNKNOWN 不重交的保护仍不可替代；sudoers 也不校验脚本的原始字节，必须独立验 root-owned/bootstrap/Manifest 来源。**本批不安装 sudoers、不新增 NOPASSWD:ALL、不更改 cloud-init 或备份 helper、不执行现场 sudo/安装**。当期 G5/首次安装仍 NO-GO。生产写入、准确命令审阅及撤销须以后另获独立授权。详见 [FI-MAC 精确 sudoers 候选验收手册](../runbooks/Runtime-FI-MAC-单次精确sudoers授权候选-20261205.md)。


## 2026-12-05 — FI-MAC-1B3c Mac root 原件查询公开入口（本地开发、未授权生产使用）

**USER_APPROVED_INTERFACE_EXTENSION / LOCAL_SOURCE_EDIT / CI_NOT_RUN / NO_PR / NO_SUDOERS_CHANGE / NOT_INSTALLED / PRODUCTION_NO-GO。** 用户批准继续扩展原 `ops/release` 中受限首装操作者入口与可信只读结果查询。本批首先复用已合并的 VM `install_minimal_executor.py installation-evidence-query`，只在原 `sanq_install.py` 的既有公开只读 CLI 增加 `evidence --source-sha <40小写hex> --retention-id <64小写hex>`，通过固定 SSH profile/agent/hostkey、原只读 SSH 子进程及准确 `sudo -n -- /usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/<sha>/ops/release/install_minimal_executor.py installation-evidence-query ...` 调用，不接受任意远端命令、路径或参数。新增严格的 canonical JSON/字段集合/原代次/明确 false 授权位校验，root 拒绝或输出异常一律不宣称成功，不回显 root 查询 stderr，绝不提交、重试、清 marker、解除维护或修改 VM 原件。返回的 `STRUCTURALLY_CONSISTENT_UNDER_PRIVILEGED_READ` **不是持久安装完成证明**：`managerHistoricalCleanExitProven/installationComplete/canExecute/restoreProven` 始终 false。

**明确受控门禁：** 现有方案 B ubuntu 密码 sudo 下该固定 `sudo -n` 查询没有额外精确 allowlist 时必定被拒绝，本批**不**擅自设置广泛 NOPASSWD、部署 sudoers、安装 bootstrap 或打开生产 SSH；单独审阅准确 source/retention 白名单、来源/owner、撤销和现场授权后才能在合规目标读取。已审私有 `sanq_install_live.py` 虽具活管道原语，公开 `installation-submit` 仍不存在；当前 G5 只读查询入口开发不等于首次安装提交 peer 完成，先继续审查 AWS 独立证据、离机 fsync 和实时身份/权限协议，禁止为赶进度直接公开私有 submit。**没有持久后清标记可信历史终态合同（B）**，需要单独设计。新增聚焦离线回归到既有 `test_sanq_deploy_install_status.py`，原 status/check-target 行为不变。CI 在用户批准远端交付后以 GitHub Actions 为准。


## 2026-11-03：Mac 人工 sudo TTY 通道与现有非交互边界并存（本地待审）

**USER_APPROVED_ARCH_CHANGE / LOCAL_CODE / CI_NOT_RUN / NO_PR / NO_PRODUCTION_WRITE。** 用户在 2026-11-03 明确授权方案 C（单独显式人工 SSH TTY sudo 密码通道），不授权放宽旧 `ssh -n -T`、`sudo -n`、增加全局免密 sudo、修改生产实例或使用生产 Runtime 更新。现有部署工具未安装在生产；root 查询 PR #3080 已 CI SUCCESS 合并 `dev` `19237f13`，仍非生产验收。

在 Mac Runtime/Ops adapter 中新增 `ops/release/sanq-deploy-manual.sh` 和 `sanq_deploy_manual.py`，**保持现有 `sanq_deploy.py` 与 `sanq-deploy.sh` 完全不变**。手动 wrapper 通过隔离 Python3.14.10 加载已审 `sanq_deploy.py` 的 `_operation`、`_profile`、`_agent_identity`、`_environment`、`_ssh_argv`；沿用原准确 plan/发布/回滚/查询/确认 flag，禁止任意远端 shell/路径/host/其他 SSH 参数。只对人工新通道替换 SSH 的 `-n -T` 为 `-tt`，并以 `sudo -k -p` 让远端 SSH PTY 直接提示密码；Mac Python 不接受密码输入、`sudo -S` 或 askpass，且每次要求真实本机 TTY。严格保留原 hostkey pin、唯一 SSH Agent 身份、禁止转发及单次进程模型。

SSH 输出为非结构化人工显示：限定字节数、时限、UTF-8 与终端控制字符，不原样转发不可控 Escape，流式可见的字节不能在失败时收回。信号/超时/非零 exit/来源漂移均只给出未知状态并恢复 TTY；即使 exit=0，也只能说明 SSH 原生子进程返回，VM 任务及发布成功必须以原 VM 权威状态证实，绝不自动重提。新增 `ops/release/tests/test_sanq_deploy_manual.py` 只使用离线假进程/管道，未执行实际 SSH；现场真实密码不进入测试、仓库、日志、内存状态或凭据文件。

此新增通道是对旧 Mac 传输安全边界的**并列显式扩展**，不是原非交互客户端的兼容性放宽；不添加 VM root entry、sudoers allowlist、root-owned shell、持久状态、依赖、API/Prisma/CI 工作流、九 helper/17 Bundle 或业务部署单元，不改原首次安装 `installation-submit` 的实时证据帧。仍需 GitHub Actions 和本机真实 Mac 验证；生产 sudoers 由独立授权的维护阶段配置，具体旧规则、cloud-init 和后续备份仍为外部门禁。实施预案参见 [sudo 密码切换就绪包](../runbooks/runtime-ubuntu-sudo-password-cutover-readiness.zh-CN.md)。

## 2026-11-02：FI-MAC-1B3b 受限 VM root 只读证据查询入口（本地代码待审）

**LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / NO_PR / SUDOERS_NOT_INSTALLED / PRODUCTION_NO_GO。** 用户已明确批准**开发**单用途 root 只读取证入口（原权限边界 A），但未授权生产部署、现场执行、扩大写权限或新增持久后清标记终态（权限边界 B）。新本地分支 `feat/runtime-fi-mac1b3b-root-readonly-report-20261102` 基于已合并 PR #3079 的最新 `origin/dev`。

在 **原 VM 安装器 owner** `ops/release/install_minimal_executor.py` 中新增唯一固定命令 `installation-evidence-query --source-sha <40小写hex> --retention-id <64小写hex>`，严格 argv 顺序/数量，仍须已有 `/usr/bin/python3 -I -S -B`、root 和受信固定 `/opt/sanq/install-bootstrap/<sha>/` 的五来源约束；与写入型 `installation-submit` 独立，绝不调用 submit/run/cleanup。只打开既有 root `deploy-state` / `installation-runs`，使用**原** `_private_session(create=False)`、`.release.lock` 和 `.prepare.lock` 非阻塞双独占锁，使用原受限 FD/NOFOLLOW、目录/lock 指纹、保留材料哈希/来源核对、唯一事务原件、recovery/snapshot/offhost 的原 VM 完整审阅器。缺失、重复、外来文件、跨代次、变更、持锁失败、maintenance marker 存在、任意源校验失败均返回无详情的 `BLOCKED`，保留现场不修改。

使用原固定 `systemctl show sanq-runtime-install-<retention>.service` 属性表检查当前 manager；不接受活动/异代次/非 transient unit。已回收 unit 仅为**当前未找到**，不作为历史 success。读完重查双锁、原件和目录/保留材料、marker、manager；输出只包含同代次身份、前置 completion 摘要、是否两次观察到 marker 缺席、是否当前 unit loaded 和所有失败封闭字段。即使返回 `STRUCTURALLY_CONSISTENT_UNDER_PRIVILEGED_READ`，`managerHistoricalCleanExitProven=false`、`verificationFactsRecomputed=false`、`installationComplete=false`、`canExecute=false`、`readyToInstall=false`、`restoreProven=false`；返回没有私密恢复归档、数据库/环境/密钥、调用方控制路径或状态改变指令。

**本批不修改任何 sudoers，不引入可由普通 Mac 客户端调用的查询命令，不修改安装记录持久化合同、Docker/服务、Manifest、Python 依赖或数据库**。将来 sudoers allowlist 的**准确 source/retention 实参、所有权/权限、加载和撤销**必须在独立生产投放审阅下完成；既有 production VM 缺少 `/opt/sanq/deploy-state`，当前任何 root 原件读取仍不能成功，属 `BLOCKED` 而不是安装失败结论。仅本地离线 Python 测试定义，MCP-workspace 不能执行；GitHub CI 和真实 Mac/VM 权限专项验收仍待进行。原权限评审见 [FI-MAC-1B3b 设计](Runtime首次安装可信只读取证权限评审.md)。

## 2026-11-01：FI-MAC-1B3b 可信 VM 只读取证权限边界（本地设计，待独立批准）

**DESIGN_ONLY / PRIVILEGE_REVIEW_REQUIRED / NO_PRIVILEGED_IMPLEMENTATION / PRODUCTION_NOT_INSTALLED。** FI-MAC-1B3a [PR #3078](https://github.com/sanqin888/sanqinMVP/pull/3078) 最终 HEAD `ab047022e11f97019aedff78cb0940b2de5e6164` 的 [CI #7856](https://github.com/sanqin888/sanqinMVP/actions/runs/41325902899) 全部必需检查 SUCCESS，已 squash 合并 `dev` `c71cd2eaa0c5c5847c14e14bcdb8379993ebb80e`。审计发现现有 VM `_private_session` 强制 root 并持原两把排他锁，Mac 现有 `status` 只允许固定非特权 `systemctl show`；因此无新权限时无法可信地读取 root 原件、判维护标记真实缺席或核历史 cleanup 完成。`completion.json` 仍是 PRE-CLEAR 原件，且 unit 可能被 manager 回收；原字节摘要一致不是历史成功证明。

本批只编写[FI-MAC-1B3b 权限评审与设计](Runtime首次安装可信只读取证权限评审.md)，列出最小固定 root 只读报告器、来源与事务/两锁/marker/manager 绑定、隐私数据最小化、不可证明历史成功时的 UNKNOWN 语义、负向测试清单及三种替代路径。**没有新增特权 CLI、sudoers、root 读取代码、持久终态合同、生产操作或安装许可。** 新增特权查询入口、后清标记持久成功证据和生产现场调用分别需要用户单独授权；此处停止在本地设计审阅，生产首次安装继续 NO-GO。

## 2026-11-01：FI-MAC-1B3a 首次安装持久原件 PRE-CLEAR 离线摘要审阅（已合并 dev）

**SOURCE_CI_VERIFIED / PR_3078_MERGED_DEV / PRODUCTION_NOT_INSTALLED。** PR #3077 最终 head `bf05e3a282347ae76409b7a87985f0515e47a24a` 的 [GitHub Actions](https://github.com/sanqin888/sanqinMVP/actions/runs/41320794040) SUCCESS，squash 合并 dev `5c98c0a0ad329849024b78cbdf90e806a2bb35e8`。FI-MAC-1B2d 首次安装 SSH 私有 transport 已进入 dev，但仍未接入真实安装 CLI。

在 Mac 只读内存分析层新增 `ops/release/sanq_install_result.py`：输入只能是由后续**另行审查的可信 VM 只读取证**提供的 7 个准确原始字节对象（`intent.json`、`writers.json`、`recovery.tar`、`recovery.json`、`snapshot-review.json`、`snapshot-offhost.json`、`completion.json`）；核 sourceSha/retentionId/installationId 精确一致，按 VM 既有 canonical JSON/v1 字段校验关键身份和 false 权限，重算六份原件 SHA-256，并重建 `active.json` 原始逻辑的标记摘要与 `completion.json.markerSha256` 比对。拒绝缺失文件、外来文件、重复键、非规范记录、摘要篡改和来源身份错代次；此模型不访问真实 VM、AWS 或 systemd、不读生产私有目录、不创建新状态权威。

**最关键的架构事实：VM `completion.json` 是在清除 `active.json` 维护标记之前创建的，且该原件 `installationComplete=false`、`phase=PREPARED_BEFORE_MARKER_CLEAR`。** 该持久记录本身绝不表明维护标记已清除、任务成功、原业务容器健康。另有 `verificationSha256` 来自 VM 原流程**内存中的**最终 `facts`；此七文件集并不独立包含其原始字节，当前只能核该哈希格式，不能重算或认证；`recovery.tar` 与 snapshot/offhost 的完整语义验收仍归 VM 原有验证器，便携模型仅核部分结构与原字节摘要，明确返回 `verificationFactsRecomputed=false`、`vmOriginalsAuthenticated=false`、`vmSemanticValidationComplete=false`、`maintenanceMarkerAbsentObserved=false`、`installationComplete=false`，不将摘要一致升级为真实安装成功。

**下一阶段 FI-MAC-1B3b** 须单独设计/审查 VM 侧 root 权限下的只读原件取证与稳定来源、准确事务代次、维护 marker 真实缺席与两锁、systemd 收口及必要应用健康证据；任何新增 sudoers/公共命令、生产执行/安装须另外审阅授权，不能通过离线一致性自动放行。无第三方依赖、DB 迁移、原 VM 命令或权限改动；MCP workspace 未运行测试，PR #3078 CI 已通过，Mac 真机仍待审查。

## 2026-11-01：FI-MAC-1B2d 单代次活 SSH 传输适配层（已合并 dev）

**FI_MAC_1B2D_SOURCE_CI_VERIFIED / PR_3077_MERGED_DEV / LIVE_PRODUCTION_NOT_EXECUTED / INSTALL_CLI_DISABLED / NOT_INSTALLED。** FI-MAC-1B2c PR #3076 最终 HEAD `2e76a8d371e81cdc6215547751b9a832dd10ea8d` 经 [GitHub Actions run 41312398199](https://github.com/sanqin888/sanqinMVP/actions/runs/41312398199) SUCCESS，squash 合并 `dev` `df5c0eecb6e329bdd268081e40fd1d6601b3ed59`。在原 Ops/Mac 专属层新增私有 `sanq_install_live.py`，为**未来受审阅安装入口**准备一次性可双向通讯的 SSH 子进程、固定 VM `installation-submit --source-sha <40hex> --retention-id <64hex>` 命令及 3 组输入/输出帧。继续使用 `sanq_deploy.py` 的主机、公钥、SSH Agent 已加密身份选择、`-F /dev/null`、hostkey 与禁转发参数；仅为此新受限操作删除普通客户端的 `-n`，保留 `-T`。不修改或放宽原普通更新 SSH 客户端。

通过同一个 FI-MAC-1B2a `Review` 只接受按序的 target/snapshot/index 3 个 VM 原始请求。回传 target 必须是原本已核 SHA-256 的同一 target bytes；snapshot reply 必须精确匹配同一 `EvidenceReview.inspect` 通过的原件 SHA-256；第三回执必须匹配 FI-MAC-1B2c 经独占文件创建、fsync、只读回查才生成的 ACK SHA-256。三回合使用同一 source/retention/installation/challenge，不接受泛化远端命令、CLI 覆盖、错代次、重放/乱序、非 canonical 帧、任意提前许可。所有 IO 保持单 child、限定帧大小/超时、非阻塞 stdout/stderr、stderr 有界吞弃、异常失效，不自动 SSH 重连/重提 systemd service/清空原件/重开服务；关闭仅清理由**本次**创建的本地 SSH 进程，不停止不明身份远端安装 unit。读取全部 stdout 至 EOF 并核本地 SSH child 原生零退出后，只能声称 `SSH_CHILD_EXIT_ZERO_OBSERVED`，安装完成/可执行/已恢复等仍全部 false。

**本批没有把 `open_live` 接入 `sanq-install.sh`，没有 `submit` 公开命令，也没有实际向 VM/AWS 发出请求。** 创建此私有传输层并不代表当前生产 sudoers 已授权执行命令；真实目标来源、AWS 快照人工真实性、完整工作流独立批准、live peer 端到端验收及持久安装完成审计依然 OPEN，不能照此直接操作生产。新增 Python 3.10/3.14 本地子进程管道夹具，不调用实际 SSH、systemd、VM 或 AWS；未在 MCP-workspace 运行，需 PR CI 验证、Mac 真机专项验收。原 VM 安装器/九 helper/17+Manifest/双锁/三永久 gate/依赖/数据库及业务模块均未修改。详见 [Mac 首次安装操作手册](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## 2026-10-31：FI-MAC-1B2c 单代次 Mac 离机索引落盘与原生 ACK（已合并 dev）

**FI_MAC_1B2C_SOURCE_CI_VERIFIED / PR_3076_MERGED_DEV / MAC_FSYNC_NOT_TESTED / LIVE_SSH_PEER_OPEN / NOT_INSTALLED。** [PR #3075](https://github.com/sanqin888/sanqinMVP/pull/3075) 最终 head `c50651512e3b286aa2fe94117903631fdbaed8ff` 的 [CI #7850](https://github.com/sanqin888/sanqinMVP/actions/runs/41263390290) SUCCESS，已 squash 合并 `dev` `ba5a07f7508a4b22444609c15134fc30d842b4c6`。本切片从该 `origin/dev` 基线添加纯本地、尚未挂入 CLI 的 `ops/release/sanq_install_offhost.py`：只有同一 `Review` 完成三帧、同一 `EvidenceReview` 已核快照声称材料、第三帧**原始字节** SHA-256 与原会话完全相符、索引中的 ARN/名称/创建与可用观察时间/可用区均与先前证据声称一致、操作者显式确认目标目录在 Mac 本地离开 VM，才尝试落盘。失败/不确定结果消耗本轮，不重试、不覆盖、不清理部分文件。

落盘严格要求非 root Linux/Darwin、操作者预先准备的绝对路径、可信非符号链接目录链、本人独占 0700 最终目录、≥1 MiB 余量；以固定 `snapshot-index-<installationId>.json` 在目录 FD 下 `O_EXCL|O_NOFOLLOW` 创建 0600 原 canonical 索引，文件及目录 fsync，Darwin 还必须成功 `F_FULLFSYNC`，之后按 FD/路径元数据和原字节读回比对。全部完成后才返回**原 VM `_snapshot_index_ack_value` 所接受的** `sanq-minimal-snapshot-index-ack` canonical 字节，`operatorConfirmedOffHost/clientIndexDurable=true` 仅陈述操作者确认和本机同步完成；`canExecute/recoveryReady=false`。本地证据与 ACK 不认证 AWS 来源、SSH 对端、实际 VM 收件或恢复能力，且当前模块不会发出 ACK；真实 Mac 文件系统/电源故障耐久性仍待验收。

这是 Runtime/Ops 内部兼容增量，不变更 VM installer/权威合同、`sanq-install.sh` 公共命令、sudoers、两锁、17+Manifest、业务部署单元、依赖、schema 或持久状态权威。测试在 Linux 临时私有目录中模拟创建/回读、对照原 VM ACK 验证器、错代次/证据/路径/权限、覆盖、fsync 与 Darwin fullsync 故障；MCP-workspace 不可运行测试，待 GitHub CI 和 Mac 真机验证。**真实受控 SSH 双向操作者通道、独立 AWS 来源核实、VM 回执送达、持久安装完成链审计及生产安装均仍 OPEN/NO-GO。** 详见 [Mac 首次安装运行手册](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## 2026-10-31：FI-MAC-1B2b 快照操作者证据离线同代次校验（已合并 dev）

**FI_MAC_1B2B_SOURCE_CI_VERIFIED / PR_3075_MERGED_DEV / LIVE_OPERATOR_PEER_OPEN / NOT_INSTALLED。** [PR #3074](https://github.com/sanqin888/sanqinMVP/pull/3074) 最终 head `81c1361498b805dbfb7bb82c5f28e0a267e1ad21` 的 [CI #7845](https://github.com/sanqin888/sanqinMVP/actions/runs/41258526051) SUCCESS，squash 合并 `dev` `1d51884cd227041bb50d6ecd2121b58699d22b0c`。从该基线新增 `ops/release/sanq_install_evidence.py`，只提供**内存、无网络、单次** `EvidenceReview`，供未来 Mac 操作者在已由 FI-MAC-1B2a 核验的同一个 snapshot challenge 下，对其自行取得的 canonical `sanq-minimal-snapshot-evidence-reply` 原始内容进行结构比对；不进入 VM 提交、更新、授权或回复阶段。

校验既有 VM `_installation_snapshot_reply_value` / `_installation_snapshot_content_value` 的同代次 `installationId/intentSha256/writersSha256/archiveSha256/receiptSha256/challenge`；手动 Lightsail `InstanceSnapshot` ARN/快照挑战名称/`available` 状态/来源实例与账户区域、`isFromAutoSnapshot=false`、无附加磁盘、原单系统盘大小/可用区，操作者 `operator-authenticated-aws-session` 自述字段，以及挑战准备 → 请求发出 → 创建 → 可用观察 → 收到响应的时间顺序。输入重复/污染/越界/字段篡改/旧代次或时间倒序均阻断该内存评审，不自动重试；只输出本次材料散列和明示的`awsOriginAuthenticated=false`、`snapshotAvailable=false`、`operatorReplyGenerated=false`、`canExecute=false`、`installationComplete=false`。这仅是操作者自述材料**结构匹配**，不认证 AWS 会话、创建或存在性、可信时间、快照的恢复能力，也不把验证结果包装成 VM 可接受的回复。

原 `sanq-install.sh status/check-target`、FI-MAC-1B2a 3 帧模型、VM installer、两锁、17+Manifest、root/SSH 权限和任何业务模块均不修改；无新依赖/常驻服务/数据库迁移。本批 PR #3075 已经 CI #7850 SUCCESS 并合并 dev `ba5a07f7508a4b22444609c15134fc30d842b4c6`，但 Mac 真机未实测。真实 Mac 双向 SSH live peer、独立 AWS 来源验证、经人工批准的原始回执送达、离机强制同步、持久安装结果查询仍须后续各自验收；在完成前 `NO-GO`。详见 [首次安装 Mac 运行手册](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## 2026-10-31：FI-MAC-1B2a 安装交互请求帧单次序列模型（已合并 dev）

**FI_MAC_1B2A_SOURCE_CI_VERIFIED / PR_3074_MERGED_DEV / LIVE_PEER_OPEN / NOT_INSTALLED。** PR #3073 最终 head `7b62644c35e89e52ee7fb42b985ad708623a91c7` 经 [CI #7843](https://github.com/sanqin888/sanqinMVP/actions/runs/41254772514) SUCCESS，已合并 `dev` `e751c8f6416aedce5af00e703480340ccedccb2d`。在原 Mac first-install 模块旁新增仅离线调用的纯请求帧校验模型 `ops/release/sanq_install_frames.py`，不修改现有 VM `installation-submit/run/cleanup`、release/public CLI 或 Mac 已交付 `status/check-target` 的实际行为。

对本次唯一进程内会话仅容许依序观察三个 **VM → Mac 请求**：固定首帧 `sanq-minimal-install-target-request` (准确 sourceSha/retentionId/30s/权限 false)；`sanq-minimal-snapshot-evidence-request` (固定 targetInputSha256、实例绑定、同一 installationId/challenge、1800s/权限 false)；`sanq-minimal-snapshot-index-transfer` (原同一安装 ID、retention/source、challenge、同源摘要、索引真实 canonical bytes/hash/长度、VM 固定原件路径和 false 权限)。任何乱序、重复、非规范 JSON、外来 source/retention/安装 ID、快照挑战或离机索引、字段不完整和权限 true 均 fail-closed，并使该内存模型终止；不收养新运行代次。

该模型**不读取 SSH、发送回复、创建快照、提交安装、进行真实离机 fsync、签发完成凭证、允许重试或清理事故证据**；三帧观察全通过仍一律输出 `operatorReplyGenerated=false`、`snapshotAvailable/offHostRetentionConfirmed/installationComplete/canExecute/readyToInstall/restoreProven=false`。需要先通过 FI-MAC-1B1 的用户真实 AWS 目标文件/固定 SSH profile 比对，再由后续受控双向通道在同一内存作用域使用模型；不能仅凭模型代替实际独立 AWS 来源核实或持久回执。未来需要完整 Mac 受限 SSH 交互执行、三种回复格式、安全写入本机离机索引及准确完成证据查询；新 sudoers/生产权限/模块边界均未授权。详见 [首次安装 Mac 状态/帧预检手册](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## 2026-10-31：FI-MAC-1B1 操作者 AWS 目标材料本地预检（本地待审）

**FI_MAC_1B1_LOCAL / CI_NOT_RUN / MAC_NOT_TESTED / LIVE_INSTALL_PEER_OPEN / NOT_INSTALLED。** 基于 PR #3072 已合并 `dev` 的 FI-MAC-1A，只扩展原独立 Mac `sanq-install` 入口的 `check-target`，不修改普通更新客户端或 VM 安装器。`check-target --source-sha <40hex> --retention-id <64hex>` 只从本人 home 中固定文件 `sanq-install-target.json` 读取严格 canonical JSON（单链接、本人 0400/0600、≤64KiB、nofollow、FD/目录身份首尾重核），不接受目标路径或 SSH 参数覆盖。精确比对 `~/.sanq-deploy` 固定主机及已独立核验的主机公钥指纹；参照 VM 既有 `sanq-minimal-pre-snapshot-target` v1 结构核实例 ARN/region/account、单系统盘、挂载和 operatorConfirmed 原生布尔。结果只输出请求身份、原字节摘要、结构判断；`awsOriginAuthenticated`、`operatorEvidenceIndependentlyVerified`、`canExecute`、`readyToInstall`、`installationComplete`、`restoreProven` 恒 false。该检查无法替代操作者真实 AWS 会话、云 API 原始响应/来源独立审查、现场存储绑定、快照及离机耐久验证，禁止自动提交。

本批属于 Ops 内部、兼容的只读增量，不改变 VM 17+Manifest、九 helper、原两锁、提交/管道/安装完成合同、权限或持久化；新增聚焦离线模拟测试，未在 MCP workspace 运行；CI、Mac 真机、AWS/生产安装仍未执行。**后续 FI-MAC-1B2** 才设计严格双向 SSH 首帧、快照挑战/离机材料应答及与原任务代次绑定的持久结果查询。详见 [FI-MAC-1B1 操作说明](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## 2026-10-31：FI-MAC-1A 首次安装任务只读观察入口（本地待审）

**FI_MAC_1A_LOCAL / CI_NOT_RUN / MAC_NOT_TESTED / INSTALL_OPERATOR_PEER_OPEN / NOT_INSTALLED。** 在现有 Mac 独立 Python3.14 入口、SSH Agent 绑定与三文件 profile 上增加只读 `sanq-install.sh status --source-sha <40hex> --retention-id <64hex>`，复用原 SSH 传输，不更改普通 `sanq-deploy`。仅允许固定 systemctl show 的11个已知 manager 字段；已加载 unit 必须精确匹配两条受审阅的 installation-run / installation-cleanup systemd argv、Transient 与 oneshot 身份；not-found 不等于可重试。无远端代码写入/任务提交、无 sudoers/agent forwarding/任意 SSH 命令、无安装完成许可。实际 VM 高权限受控 installation-submit、Mac 快照/离机交互、持久结果只读对账仍为 OPEN，不能据本次状态查询执行生产安装。详见 [FI-MAC-1A 运行手册](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

## Mac固定Python3.14启动与本地预检（本地待审）

**MAC_PYTHON314_LAUNCHER_LOCAL / CI_PENDING / MAC_PREFLIGHT_NOT_RUN / NOT_INSTALLED。**

基于PR #3069合并dev `b29772c9d93a26d4d792c218a5ea2020d0589de2` 的本批继续接入Mac。操作者已报告独立安装命令 `/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14 --version` 返回Python3.14.10；这只确认该路径可启动并报告版本，不代替客户端/SSH或解释器来源验收。既有Mac登记为macOS10.15.8、x86_64、Apple系统Python3.8.2与OpenSSH8.1p1／LibreSSL2.7.3。

sanq-deploy.sh已改为固定调用上述3.14框架路径，保持-I/-S/-B及-X pycache_prefix=/dev/null。文件缺失时直接阻断，无PATH、环境、CLI或系统Python回退；不覆盖Apple管理的/usr/bin/python3，不变更VM解释器。普通客户端语言版本门槛仍为3.9+，但交付启动器准确选用用户已安装的3.14路径；继续保留独立安装路线，不将兼容旧3.8列为必做交付项。

新增local-check纯本地诊断：核普通Mac/CPython、隔离参数，观察pythonExecutable、configuredLauncherPython、版本和架构；home只读dir_fd/NOFOLLOW身份核对，匿名非阻塞管道/select观察；复用既有固定SSH选项，以-F /dev/null、数字回环目标和-G解析配置，移除远端命令槽，stdio丢弃、10秒预算和最小无agent环境。已按[OpenSSH8.1源码](https://github.com/openssh/openssh-portable/blob/V_8_1_P1/ssh.c)核-G在连接及身份密钥加载前退出。诊断不读取本地profile/私钥、不连接VM、不创建配置；这些只是运行观察，不是受保护加载器或来源证明。

只在完整检查后输出观察JSON；sshConnectionTested/remoteOperationPerformed/readyToInstall/canExecute始终false。Python3.8可观察但报告releaseClientVersionSupported=false并返回1，普通发布仍阻断；本地诊断0也不等于真实认证、VM工具安装或首次安装就绪。超时/非原生返回/缺失API/home替换阻断且不输出半份成功；中断恢复原信号处理。独立升级Python不代表系统SSH或LibreSSL同时升级，其实际行为仍待Mac只读验证。

本批共新增12项测试定义：local-check的11项（真实目录FD/管道、最小环境/固定-G、版本分支、原门槛、平台/root/隔离参数、未知/超时/缺失API、真实home替换、窄CLI、中断及CI主机本地-G）；另加固定解释器缺失不回退测试。原26项Mac测试继续回归，现合计38项。shell夹具先断言交付路径固定，只有一次性测试副本替换为当前CI解释器以核含空格路径/恶意PATH及pathlib/json阴影模块；交付脚本没有测试覆盖开关。新增CI步骤在ops_release范围使用精确CPython3.14.10 x64运行这38项Linux离线夹具，update-environment=false，原3.10和C1步骤保持；该结果不能代替用户Darwin/PSF安装器/OpenSSH8.1实测，当前尚未运行。

源码/测试Python3.8 AST、符号表与读回/差异静态检查完成，CI配置同步静态核对；MCP-workspace未运行lint/build/test。初始head `9a8128c31ad8e5edfb52b90069a2880f0299a852` 的[CI #7838](https://github.com/sanqin888/sanqinMVP/actions/runs/41232185005)在默认Release中新local-check测试处中止：测试sys.flags桩缺少Python3.14 argparse/importlib使用的ignore_environment/verbose，未形成完整Release计数，后续3.10/3.14专项/Runtime/C1未运行。仅修测试桩以保留实际解释器的全部公开非callable字段、覆盖三个隔离值，并在原CLI测试核ignore_environment/verbose不丢失；客户端运行逻辑不变。将原新增3.14专项提前到耗时Release全量之前以尽早暴露兼容问题，原全量步骤全部保留，仍为38项Mac测试，无跳过或放宽门槛。owner/依赖图已审阅，基线无变化：无VM helper/永久unit/业务schema/迁移/外部运行依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及C1/CPython/R2暂停研究保持。本批已推送PR #3070，修订后CI待验；真实Mac客户端/网络及生产/AWS/DB操作均未执行。生产首用与后置隔离/故障/恢复决策保持；下一步先经CI交付固定版本并完成Mac本地预检，再接首次安装操作者通道与完整结果查询。

## 2026-10-31：采用生产首用验证，隔离验收后置

**PRODUCTION_FIRST_USE_SELECTED / PREPARATION_OPEN / PRODUCTION_NOT_EXECUTED / ISOLATED_VALIDATION_DEFERRED。**

用户已决定：完成必要代码与操作准备后，在现有生产实例的明确非营业维护窗口进行首次正常安装／更新验证；新隔离实例及未做的隔离故障测试统一后置，完整VM／数据库恢复实演亦列入后置验证任务。本决定替代下文旧版“全部D4隔离验收通过后才能进入生产”的先后顺序；历史记录和隔离case判据保留，不将延期记为通过或删除缺口。

生产首用前仍须完成：Mac客户端兼容与真实SSH参数核验、首次安装操作者通道及准确任务结果查询；固定准确生产目标、main来源／发布镜像／Runtime归档与独立审阅的bootstrap，保持原来源、原两锁、门禁及现场检查。已登记操作者Mac为macOS 10.15.8、x86_64、系统Python 3.8.2、OpenSSH 8.1p1／LibreSSL 2.7.3；当前客户端仍要求Python3.9+，静态审阅未见明显3.9专用语法/API，但尚无3.8.2兼容实测，不能视为准备通过，也不降低版本门槛代替验证。

执行顺序为：只读预检与材料核对；落实非营业维护窗口及业务/外部写入、进行中事务处置安排；通过已审阅Mac通道提交一次受控首次安装任务；在同一任务监督和原两锁内，沿既定维护流程记录准确原件、加载门禁、禁自动重启并确认实际停写；原任务暂停等待操作者手动创建准确生产实例快照、available及内容核验，并等待原恢复材料机外耐久保存与确认；条件满足后由原任务继续工具写入及正常交接，核工具、门禁、原应用/DB/卷、策略、健康端点及真实结果。后续正常发布仅按真实需要与准确计划/批准执行，不为补验收数字在生产刻意制造SQL、连续发布或回退场景。

失败或结果未知时，按既有准确原件/同代次收尾与事故保留规则处理，核实际容器及marker状态；不自动重提、重放SQL、重开业务或恢复快照，不将本地SSH返回或旧完成审计单独升级为成功，也不把FENCE_UNCONFIRMED当停写保证。维护窗口结束时间不能作为保证恢复营业的依据；快照恢复所需的新实例与连接/切流安排仍须纳入现场恢复准备。

后置任务统一登记在D4 runbook：隔离实例创建/身份绑定、脱敏基线与隔离TLS/路由/外部调用准备、原20项隔离矩阵及未做的断线/并发/杀进程/部分写入/daemon/socket/VM重启/交接边界等故障验证、完整VM与数据库恢复实演。全部未执行项保留DEFERRED/NOT_RUN，未知项保留UNKNOWN/BLOCKED；生产现场证据按生产首用范围登记，不能冒充隔离case PASS。交付进度分开记录“生产首用验证结果”和“后置验证缺口”，不宣称完整故障/恢复验收完成，不标restoreProven或无保留MINIMAL_EXECUTOR_COMPLETE。

本批仅文档调整，已审阅owner/依赖图，基线无变化：17+Manifest、250commits/300files、九helper/三永久模板和唯一应用state保持；不新增schema、依赖、常驻控制器或绕过开关，C1受保护加载/自建CPython/R2 CA研究继续暂停。本次未执行生产/AWS/DB操作或项目测试；[PR #3069](https://github.com/sanqin888/sanqinMVP/pull/3069) head `076ef21785e44c4e8dc92d15ef09d8e92f39ed11` 经[CI #7836](https://github.com/sanqin888/sanqinMVP/actions/runs/41223126710)SUCCESS（文档范围1成功/9范围跳过，未重跑Release/Runtime）合并dev `b29772c9d93a26d4d792c218a5ea2020d0589de2`。下一步先完成Mac解释器路线与兼容核验、操作者通道及首次安装结果查询，再准备生产首用维护流程。

## 首次安装：固定transient提交与活通道继承（源码已合并）

**INSTALL_TASK_SUBMISSION_MERGED_DEV / SOURCE_CI_VERIFIED / OPERATOR_PEER_OPEN / NOT_INSTALLED。**

基于PR #3067合并dev `56d025f88771d32e999bc2949ad256c60ee71997` 创建 `feat/runtime-install-task-submission-20261030`。在既有bootstrap新增窄installation-submit入口，仅准确source-sha/retention-id，固定根解释器/源码路径和同一sanq-runtime-install-<retention>.service；以固定argv提交一次systemd-run，禁shell、任意unit/property/路径/FD覆盖、reset、自动重试或恢复。

提交前须独立审阅配置五源码，沿原两锁核私有保留材料、来源和空闲，拒绝任何既有/部分安装事务及维护证据；只读namespace不创建新许可。持原五源码FD贯穿提交、等待和返回检查，但提交前释放原两锁，由run/cleanup各自重取。借用stdin/stdout活管道或TTY、钉身份，以--pipe直接传递，复用目标首帧及原快照/离机协议；不注入额外成功JSON，不转发调用者环境/令牌，stderr隔离，现存严格角色审计继续执行。

按[systemd-run v249文档与源码](https://github.com/systemd/systemd/blob/v249/src/run/run.c)核--pipe/--wait、AddRef、manager Result和退出码传播；[service语义](https://github.com/systemd/systemd/blob/v249/man/systemd.service.xml)及实际退出分支已核。将本首次安装任务的RemainAfterExit改为no：oneshot主进程退出后自动进入ExecStopPost再停用，避免成功后持续active使等待不能完成；普通release_task既有协议不改。固定Restart=no、KillMode=control-group、Delegate=no、CollectMode=inactive、SendSIGKILL=yes，启动7200秒/停止900秒、失败模式terminate；角色manager固定show由34到41项，同步复核这些属性，超时字符串按[systemctl属性输出源码](https://github.com/systemd/systemd/blob/v249/src/shared/bus-print-properties.c)限定2h/15min。

本地等待客户端10000秒总预算、分段有界wait，来源/通道持续复核；仅准确原生零返回且预算/末尾上下文正常才返回0，含义为本次活等待链成功观察，不新增磁盘完成许可。异常/非原生返回/中断/SystemExit(0)/预算过期一律非零；只对本次Popen等待客户端尽力terminate/kill并有界回收，不对未知代次unit发stop/reset/start。unit仍由manager独立管理，非零不证明任务取消或停写；按同一身份核事实，不自动重交。成功unit可被正常回收，已有事务仍阻止新提交，不能据“unit不存在”恢复或重放。

新增17项测试定义：真实保留材料/五源码FD/原两锁、一次性子进程的实际管道继承，及模型等待客户端的固定参数、环境隔离、锁释放、单次提交、源码/活通道漂移、旧/部分事务与维护证据、返回未知/信号/非原生值、中断/超时/有界回收、窄CLI和manager期限属性拒绝。一次性子进程不执行systemd或安装器，实际systemd/SSH继承与故障行为仍未实测。Python3.10 AST/符号表与静态差异核对完成；MCP-workspace未运行lint/build/test，[PR #3068](https://github.com/sanqin888/sanqinMVP/pull/3068) 最终head `0fcf3f781adcfa194aa5684103fdfcf2d856310a` 经[CI #7834](https://github.com/sanqin888/sanqinMVP/actions/runs/41141055650)SUCCESS（4成功/6范围跳过；两条Release各1547，默认893.211秒/3.10为1238.750秒；Runtime1080/12.543秒，既有C1回归412/4.830秒），已合并dev `9c9d013069bb32be6c25f4e8724daa96a55d6f88`。提交期间补一次性管道测试子进程5秒读超时，运行时代码未因该修订变化。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新已安装helper文件/永久unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。当前仅提交器与既有通道的VM端接线；Mac操作者同伴、准确目标/SSH传输、快照内容/离机耐久确认及未知结果查询交付仍待接，不能作为已验收现场安装指令。G3及真实D4仍OPEN/NOT_RUN，生产/AWS/DB未操作。完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：固定任务角色入口与成功／失败交接（源码已合并）

**INSTALL_TASK_ROLE_ADAPTER_MERGED_DEV / SOURCE_CI_VERIFIED / TASK_SUBMISSION_OPEN / NOT_INSTALLED。**

基于PR #3066合并dev `e31eb11c319b136b783509494feab913144cf614` 创建 `feat/runtime-install-task-role-adapter-20261030`。在既有bootstrap接入固定installation-run/installation-cleanup内部角色，CLI仅source-sha/retention-id，无host、路径或FD覆盖。独立审阅配置bootstrap后，仍须准确transient manager的PID/cgroup/argv/运行代次和原两锁/材料；普通用户直接调用不能获得安装权限。尚未提供unit提交或可用的操作者端完整通道，不作为现场安装指令。

manager固定show由31项增到34项，仅增加Result/ExecMainCode/ExecMainStatus；按[systemd D-Bus声明](https://github.com/systemd/systemd/blob/main/src/core/dbus-execute.h)与退出环境交叉核对。运行中要求未退出状态，stop-post核真实退出码或信号；原8字段关联上下文和磁盘格式保持，不把环境success、零退出或完成审计单独当成功许可。

run先持五源码FD进入有界首帧目标交互，复用既有严格目标JSON，再交完整监督安装。首帧仅请求既定数据、非执行许可；后续仍需原快照内容核验及离机耐久确认。入口先释放材料只读锁作用域，再让完整流程重取原两锁；源码FD持续覆盖通道、完整安装返回与最终退出检查。只有准确source/材料、原生完成结果及marker清除返回后才可退出0；SystemExit(0)、已观测IO错误或其他异常统一非零，不在错误路径写可能阻塞的管道。最后一次必须交互之后断连不一定可立即观测，仍须按同一任务查manager，不能自动重试。

将新建空的监督进度对象贯穿完整流程与任务返回，不接受旧/未绑定进度作为重放许可。晚到失败若已有本次原件内存所有权，重取原两锁并钉住原目录/锁文件身份、核空闲后沿用原ID尽力收尾；不能取得锁或遇到未知时保持非零，不宣称停写保证，不补造marker/成功记录。原观察异常已收尾时不重复本次内存尝试。

cleanup复用同一准确原件上下文：明确失败沿用原ID收尾；干净零退出还要求marker不存在、七项完整库存及恢复/快照/离机/完成审计链一致。仅返回cleanTaskExitObserved等观察，installationComplete/canExecute/restoreProven仍false；错误、旧运行代次、部分审计或外来marker均不能授予正常交接。持久completion保持原“清marker前准备”惰性含义。

新增22项测试定义，含退出属性交叉校验、真实首帧管道、源码FD覆盖返回且原锁可重取、SystemExit/中断/非原生完成拒绝、末尾源码/通道替换、窄CLI、完整监督安装经新入口返回与晚到失败按原锁收尾、正常交接不误停、信号失败不被旧审计覆盖等。原14项manager夹具同步退出属性与受限角色解析；原失败收尾17项继续回归。源码/测试Python3.10 AST、符号表及静态差异审阅完成；MCP-workspace未运行lint/build/test，[PR #3067](https://github.com/sanqin888/sanqinMVP/pull/3067) head `cf1b91961f1135f3011271d7d3db3d1a7f9085ca` 经[CI #7831](https://github.com/sanqin888/sanqinMVP/actions/runs/41134764360)SUCCESS（4成功/6范围跳过；两条Release各1530，默认891.275秒/3.10为1265.859秒；Runtime1080/12.756秒，既有C1回归412/4.877秒），已合并dev `56d025f88771d32e999bc2949ad256c60ee71997`，无CI修复。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新已安装helper文件/unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。下一步仍须专用unit提交、操作者通道/状态结果与真实D4；实际systemd、管道继承、断连/SIGKILL/主机故障尚未验收，G3仍OPEN。生产/AWS/DB未操作；完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：同代次失败任务的原ID收尾（源码已合并）

**INSTALL_FAILED_TASK_CONTAINMENT_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_TASK_DISPATCH_OPEN / NOT_INSTALLED。**

基于PR #3065合并dev `2e6e4eb9e30d691c39c49794626a52a51da1e3aa` 创建 `feat/runtime-install-failed-task-containment-20261030`。在既有bootstrap新增私有失败收尾函数，只接准确sourceSha/retentionId；持原两锁、五源码FD及完整来源上下文，新鲜核本次cleanup PID/cgroup/argv/InvocationID，再核唯一安装事务、原intent/writers与准确关联记录。只认同一运行代次的耐久双摘要，不扫描“最新”记录，也不把它替代普通owned流程的内存证明。

退出环境按[systemd官方语义](https://github.com/systemd/systemd/blob/main/man/systemd.exec.xml)限定分类：已知非零退出/信号/超时等失败，以及success结果中的HUP/INT/TERM/PIPE信号终止可进入后续校验；success/exited/0、缺失、非规范或未知状态拒绝，均不是安装完成或跳过收尾许可。官方源码已核，实际隔离VM的systemd版本/行为仍待D4。本函数尚不能无条件挂入ExecStopPost，正常成功交接仍须后续任务入口实现。

通过本次失败身份和原件链后，按原三业务ID依次disable-restart、逆序stop；每项前后复核来源、manager、原路径/锁指纹、材料/记录、维护原件及300秒总预算。只读inspect准确原三ID，核原生状态和规范JSON策略，才能返回“本次观察已停止且禁重启”；命令回复丢失时继续其余准确动作各一次，但整体仍阻断，不重放、恢复策略、start、清/补marker、改gate或操作DB。源/manager/原件中途变化会阻断剩余动作，不宣称整体停写已保证。

已知辅助顶层对象允许保留部分输出，只核私有类型/指纹而不把内容当收尾或完成许可；未知名字/第二事务、错代次/原件/维护标记拒绝。原marker已不存在时可处理同代次明确失败，但不补造标记；部分completion也不变成成功凭证。无任何新持久记录、第二应用state或自动恢复入口。

新增17项测试定义，复用真实私有材料/原件、五源码FD和原两锁，模型化manager与Docker命令，覆盖准确顺序/原ID/DB与文件不变、失败分类/干净退出拒绝、错代次/缺关联/未知记录/第二事务、辅助残件、回复未知各一次、实际状态与原生策略校验、同字节替换/源码/manager变化、无marker晚到失败及外来marker保留。源码/测试Python3.10 AST、符号表及静态差异审阅完成；MCP-workspace未运行lint/build/test，[PR #3066](https://github.com/sanqin888/sanqinMVP/pull/3066)初始head `d644a926118b1517908f927bb361d33678960c05` 的[CI #7828](https://github.com/sanqin888/sanqinMVP/actions/runs/41114231070)默认Release实际运行1508项/691.088秒，6失败/4错误均因通用目录白名单拒绝installation-runs而提前阻断，3.10/Runtime/C1未运行。已补固定既有namespace的只读打开器（无创建/白名单放宽），并在原正向测试中断言通用打开器仍拒绝该目录；追加修复最终head `6a4204812672de5b615f27831d29aba922034410` 经[CI #7829](https://github.com/sanqin888/sanqinMVP/actions/runs/41116362520)SUCCESS（4成功/6范围跳过；两条Release各1508、Runtime1080、既有C1回归412），已由PR #3066合并dev `e31eb11c319b136b783509494feab913144cf614`。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新helper/unit/依赖，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。当前仍无公开安装CLI、专用unit提交/run/cleanup调度和正常成功交接，真实SIGKILL/断连/主机故障、快照/离机通道及D4未验收，G3仍OPEN。下一步接专用任务入口及成功/失败分支；生产/AWS/DB未操作。完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：受监督bootstrap源码FD贯穿安装（源码已合并）

**INSTALL_SUPERVISED_BOOTSTRAP_FDS_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3064合并dev `fa349da2740af9452449faab325e8f71e274b8ae` 创建 `feat/runtime-install-bound-source-fds-20261030`。受监督观察在原两锁内核准确保留材料后、现场观察与intent写入之前，进入既有五文件bootstrap来源上下文；持有原目录/文件FD直到观察退出，核私有权限、库存、原字节/身份与准确发布源码。普通分支不打开该上下文。

将本次活来源检查闭包传入owned调用；源码绑定与callable检查必须成对出现。首次manager前后、持续task_check/recheck/check_owned及返回/上下文正常退出复核源码，拒绝同字节替换、权限或内容变化，不重新绑定新原件。沿用原件关联和事故保留，不新增磁盘许可、应用state或恢复重试。

新增12项测试定义：真实临时五文件/FD、原两锁与已有现场模型，覆盖FD生命周期、初始坏源码、writers后同字节替换、gate后权限变化、关联后漂移、普通分支隔离、缺失检查拒绝；另覆盖受监督完整安装模型的关联/惰性完成审计、首个工具写入前、应用启动后及清marker后的源码变化。同步原10项受监督writers夹具以提供真实惰性源码文件。解释器/导入元数据与manager、Docker/systemd/HTTP仍为模型；快照/离机同伴仅既有测试夹具，不能代替真实通道与D4验收。

完整源码FD复核发生在Python导入之后，仍必须先由独立操作者审阅并配置bootstrap；这不是暂停中的受保护加载器研究。当前仍无公开安装CLI、专用unit提交/run/cleanup或独立收尾；最后清marker后错误不伪造标记/完成回执，既有按原ID尽力收尾不等于SIGKILL/主机故障停写保证，G3仍OPEN。

源码/测试Python3.10 AST、符号表及静态差异审阅完成；MCP-workspace未运行lint/build/test，本批[PR #3065](https://github.com/sanqin888/sanqinMVP/pull/3065) head `a244e6218b951757a7305087a073d0a9d4a08ce2` 经[CI #7826](https://github.com/sanqin888/sanqinMVP/actions/runs/41109645658)SUCCESS（4成功/6范围跳过；两条Release各1491、Runtime1080、既有C1回归412），已合并dev `2e6e4eb9e30d691c39c49794626a52a51da1e3aa`，无CI修复。已审阅owner/依赖图，基线无变化；无业务schema/迁移、新helper/unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。下一步仍为安装专用提交/run/cleanup与真实快照/离机通道和成功/失败交接；生产/AWS/DB未操作。完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：受监督writers阶段与登记时序（源码已合并）

**INSTALL_SUPERVISED_WRITER_HANDOFF_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3063合并dev `06170a4af56ae2f0cd8b1c3dbbb97ce18b8aecec` 创建 `feat/runtime-install-supervised-writers-20261030`。将私有可选_task_source_sha从完整现场观察传到owned安装调用，要求已有完整writers观察且准确匹配保留材料/现场源码。首次manager核验在intent/marker/gate写入之前；空观测、错源码或非run角色提前拒绝。recheck、check_owned及末尾返回持续核同一manager运行代次，拒绝中途换代，不收养新任务。

受监督分支在原writers已耐久保存并核对后、freeze回调之前调用受控关联登记；其原件清单及退出校验继续钉准确字节/身份。新增taskHandoff摘要输出，canExecute/installationComplete/restoreProven保持false。新增私有_save_supervised_installation_writers仅走到保存证据阶段，不冻结、不安装工具；完整安装私有包装器可显式传task_source_sha，未传时原分支不查manager、不创建关联文件。

目前没有公开安装CLI、专用unit提交、run/cleanup或自动恢复。manager校验含既有bootstrap固定路径/解释器前置，但完整源码FD持有仍须后续受限任务入口负责；本次不能把路径、CI模型或已有completion审计当安装许可。新增完整包装器参数的测试只核传递，不能代替全流程快照/通道或真实systemd实测；SIGKILL、主机故障及最后清marker未知仍未验收，G3保持OPEN。

新增10项测试定义，以已有现场模型、真实私有文件与原两锁，模拟manager核保存原件后登记、freeze之前时序、连续代次、manager初始失败/空观测、错源码、同步未知保留、原分支隔离及完整包装器参数。新增源码/测试Python3.10 AST、符号表与静态差异审阅完成；MCP-workspace不运行lint/build/test，本批[PR #3064](https://github.com/sanqin888/sanqinMVP/pull/3064) head `58fad5fb8c1279221ce0aa0647a926e532225bb1` 经[CI #7824](https://github.com/sanqin888/sanqinMVP/actions/runs/41097966917)SUCCESS（4成功/6范围跳过；两条Release各1479、Runtime1080、既有C1回归412），已合并dev `fa349da2740af9452449faab325e8f71e274b8ae`，无CI修复。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新helper/unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。下一步完成受限bootstrap FD持有/专用提交与run/cleanup、快照双帧/离机通道和成功/失败交接，再做真实D4。生产/AWS/DB未操作，完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：关联记录受控登记与清单校验（源码已合并）

**INSTALL_OWNED_TASK_HANDOFF_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3062合并dev `4c9c6bdec0e2dfc299879fa3292e9bb6a5ddb023` 创建 `feat/runtime-install-owned-task-handoff-20261030`。在既有bootstrap补受控关联记录登记：要求本次owned_records已有准确writers且无旧关联，调用方检查先通过，再核准确intent/writers原件，完成create-only IO与读回后才登记独立context副本、原字节及完整文件指纹，最后再次调用owned检查。失败保留已写文件与实际登记状态，不删除、重试或恢复营业。

将task-originals.json接入owned记录白名单、_installation_owned_run、check_owned和命名空间退出校验。仅本次内存登记证明存在时接受该成员；每次核原intent/writers关联、记录字节及完整文件指纹，拒绝同字节替换、变化的运行代次、坏证明和未知残件。没有登记的正确文件也不能被收养；这不新增第二应用state或磁盘resume许可。

受控登记本身不取得全局锁，也不刷新manager/来源；必须由上层准确原锁和受控check_owned闭包负责。新增测试使用真实临时文件及调用方持有的两个OS锁核检查时机，不代表实际VM全局锁/manager已验收。普通安装尚未调用登记生产者，仍不创建该关联文件；下一步须将它接原writers耐久之后、freeze之前，并补manager/来源新鲜检查及安装专用提交/run/cleanup。当前没有公开apply或独立收尾入口，G3仍OPEN。

新增8项测试定义，覆盖调用方锁与登记、无登记文件拒绝、旧登记/错writers拒绝、同字节替换、内存context/证明变化、同步未知保留未登记文件、末尾context失败保留登记及namespace退出。新增源码/测试Python3.10 AST、符号表与静态差异核对完成，MCP-workspace不运行lint/build/test，本批[PR #3063](https://github.com/sanqin888/sanqinMVP/pull/3063) head `cfe4d7d91e9329fed0716879fbd90aba26098e7d` 经[CI #7822](https://github.com/sanqin888/sanqinMVP/actions/runs/41092595964)SUCCESS（4成功/6范围跳过；两条Release各1469、Runtime1080、既有C1回归412），已合并dev `06170a4af56ae2f0cd8b1c3dbbb97ce18b8aecec`，无CI修复。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新helper/unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。真实D4、生产/AWS/DB操作未执行；完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：任务关联记录受限读写（源码已合并）

**INSTALL_TASK_HANDOFF_IO_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3061合并dev `125a9c0a209a3c8d00ea94d7c8df58fbd5b3188c` 创建 `feat/runtime-install-task-handoff-io-20261030`。在既有bootstrap新增固定task-originals.json的私有create-only写/读回原语，复用原run上下文与intent/writers准确关联模型；读回仍要求原run上下文，不是cleanup进程可直接使用的事故收尾API。

只接收调用者已持有的目录FD，不接受文件名或路径参数。目录root:root 0700、文件0600普通单链接，大小≤16KiB；创建前核root与空间余量，以EXCL/NOFOLLOW新建，处理短写、文件fsync、目录fsync及规范字节/完整FD/路径身份读回，末尾再核原FD、路径与目录。未知写入/同步/替换或残件均原样保留，不覆盖、截断、unlink或自动重试。结果只有摘要/指纹与installationComplete/canExecute/restoreProven=false。

这是私有IO原语，尚未接入原安装调用链、owned_records或命名空间库存；既有安装流程仍不创建此文件。原语本身不取得原两锁、不验证目录FD来自准确安装namespace、不刷新manager或验证来源/原件耐久性，这些必须由后续owned接线保证。不能凭一次读回或现存文件收养任务、执行安装/清理、跳过失败收尾或宣布冻结；未提交unit、未开放安装apply，G3仍OPEN。

新增8项测试定义，仅在真实临时目录、模型root身份和空间下验证字节/权限/双fsync、重复创建、权限/链接/部分记录、短写/零写、文件/目录同步失败及读回后同字节替换。新增源码/测试Python3.10 AST、符号表和静态差异审阅完成；MCP-workspace不运行lint/build/test，本批[PR #3062](https://github.com/sanqin888/sanqinMVP/pull/3062) head `b7f597773aa57e2cdf5b5fe42f04160e4e1bc844` 经[CI #7820](https://github.com/sanqin888/sanqinMVP/actions/runs/41086363103)SUCCESS（4成功/6范围跳过；两条Release各1461、Runtime1080、既有C1回归412），已合并dev `4c9c6bdec0e2dfc299879fa3292e9bb6a5ddb023`，无CI修复。

已审阅owner/依赖图，基线无变化；无业务schema/迁移、新helper/unit/依赖或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。下一步在原writers耐久后、freeze前接入准确manager代次/原件持久关联、owned清单和原锁，再完成安装提交/run/cleanup及快照/离机通道。真实D4与生产/AWS/DB操作未执行；完整恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：任务与原件关联模型（源码已合并）

**INSTALL_TASK_ORIGINALS_MODEL_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3060合并dev `f98e4f293f4f64e8e87df360f9f401eb0bbae9d6` 创建 `feat/runtime-install-task-originals-20261030`，在既有bootstrap增加任务与原件关联的惰性字节模型及准确核对。严格核本次run观察字段/native bool、sourceSha、retentionId、固定unit和非零InvocationID；复用原intent/writers解析与摘要绑定，拒绝另一材料、源码、安装ID、运行代次或改动原件。

规范JSON关联包含schemaVersion=1、独立kind、源码/材料/安装/unit/运行代次、intent/writers两摘要，installationComplete/canExecute/restoreProven始终false。核对只接受本次上下文和两原件重新计算出的准确字节，拒绝重复/额外字段、非规范编码或成功声明。它不证明上下文新鲜、来源可信、原件已经耐久存在或磁盘归属；不提供任何执行许可。

当前只有内存模型，未新增持久文件/安装schema写入、未接安装回调、未提交unit、不扫描/收养事故记录，也不执行Docker/systemd/SQL或清marker。未来必须在完整来源FD上下文、准确manager新鲜核对及原两锁内，接线原件耐久交接与独立收尾；本模型不能独立作为SIGKILL安全、成功后跳过收尾或resume依据，G3仍OPEN。

新增8项测试定义，复用惰性原容器事实夹具，核准确双摘要、严格上下文、错源码/材料/unit/运行代次、intent/writers变化、非规范/重复字段/伪造成功及输入预算。新增源码/测试Python3.10 AST、符号表与静态差异核对完成；MCP-workspace不运行lint/build/test，本批[PR #3061](https://github.com/sanqin888/sanqinMVP/pull/3061) head `37cfca62f7ea00e4f508e984730b8409027d43bb` 经[CI #7818](https://github.com/sanqin888/sanqinMVP/actions/runs/41079971358)SUCCESS（4成功/6范围跳过；两条Release各1453、Runtime1080、既有C1回归412），已合并dev `125a9c0a209a3c8d00ea94d7c8df58fbd5b3188c`，无CI修复。

已审阅owner/依赖图，基线无变化；17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。真实D4、生产/AWS/DB操作均未执行；完整VM/数据库恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。下一步仍须交付安装提交/run/cleanup、耐久原件关联及快照/离机通道。

## 首次安装：安装任务manager身份校验（源码已合并）

**INSTALL_TASK_MANAGER_CONTEXT_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3059合并dev `e85fb8298e07f9ef0cbbfa0e99848cd242af1a4d` 创建 `feat/runtime-install-manager-context-20261030`，继续G3安装监督的只读身份边界。在既有bootstrap增加准确retention-id固定unit名、系统Python/准确bootstrap的run与cleanup参数模型，以及有界systemctl show查询；两个内部角色尚未加入CLI，不提交unit、不开放安装apply，也不读取磁盘writers后执行停容器。

先复核既有bootstrap固定路径/解释器调用前置；完整发布源码FD验真仍须由未来上层持有，本观察函数不重新验证kit/main。校验本次manager的InvocationID并与进程环境交叉核对，要求正确主进程/stop-post控制PID、实际/proc/self/cgroup与cmdline、当前目录、精确ExecStart/ExecStopPost单条命令、root用户/组、transient/oneshot/Restart=no/RemainAfterExit=yes和固定fragment；拒绝额外ExecCondition/启动或停止动作、drop-in、环境/根目录覆盖、自定义成功退出码、未知/重复/缺失属性、错误代次与≤30秒预算耗尽。只增加准确安装unit的show读权限，不扩大普通systemd调用或添加任意命令入口。

结果仅managerContextObserved=true，installationComplete/canExecute仍false；它不是持久安装授权、冻结证明、磁盘原件收养许可或成功后跳过收尾的依据。原材料ID先于随机installationId存在；两者及原intent/writers的耐久摘要关联尚未接线，不能凭unit名反查“最新”记录。未来执行流程仍须持完整bootstrap来源上下文和原两锁，在具体边界新鲜复核manager，不能把一次只读结果长期复用。

新增14项测试定义，模拟manager输出/进程元数据而不启动systemd，覆盖主进程/stop-post、准确命令和只读show白名单、每个固定属性、代次/PID/cgroup/实际argv/目录、额外或忽略失败命令、来源先拒绝、截止与有界proc读取；两个内部角色仍被公开CLI拒绝。新增源码/测试Python3.10 AST、符号表、重复测试/空白与读回静态审阅完成，MCP-workspace不运行lint/build/test，本批[PR #3060](https://github.com/sanqin888/sanqinMVP/pull/3060) head `f8ba5d39538ea32d6ff289e4020dbafa49bc2cd6` 经[CI #7816](https://github.com/sanqin888/sanqinMVP/actions/runs/41075422332)SUCCESS（4成功/6范围跳过；两条Release各1445、Runtime1080、既有C1回归412），已合并dev `f98e4f293f4f64e8e87df360f9f401eb0bbae9d6`，无CI修复。

已审阅owner/依赖图，基线无变化；无新helper/unit/持久schema/依赖/业务迁移或第二应用state，17+Manifest/250/300、九helper/三永久模板及暂停C1/CPython/R2保持。下一步仍须接安装专用提交/run/cleanup、准确原件与invocation绑定、快照双帧/离机通道和成功/失败交接判别；真实D4与生产未执行。完整VM/DB恢复实演继续交付后，更新前手动快照/内容核验、材料/离机确认保留，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## 首次安装：固定bootstrap来源与材料保留入口（源码已合并）

**INSTALL_BOOTSTRAP_MATERIAL_ENTRY_MERGED_DEV / SOURCE_CI_VERIFIED / INSTALL_ADAPTER_OPEN / NOT_INSTALLED。**

基于PR #3058合并dev `8f0b6f11a8b61b0f83a4888764e15b2da5642998` 创建 `feat/runtime-install-bootstrap-binding-20261030`。在既有bootstrap增加有限`retain`材料入口，调用已有两锁/create-only材料保留；只保存验证后的kit/旧归档与原记录，不写Runtime、门禁或安装marker，不运行Docker/systemd/SQL，不开放安装apply或收养旧进度。

要求操作者在Python启动前独立审阅、准备固定`/opt/sanq/install-bootstrap/<准确source-sha>/`，仅包含bootstrap、release_contract、build_bundle、versioned_release_contract、runtime_trust五文件，目录root:root 0700、文件0600单链接；安装bootstrap父目录仅当前准确SHA，不自动创建/修权/清旧版本。固定系统/usr/bin/python3 CPython3.10+、Linux/root、-I -S -B及五模块准确来源；持有原目录/文件FD，结合完整Git/main发布材料逐字节核对，材料保留前后重核路径/FD/库存/完整指纹，拒绝额外文件、链接、同字节替换和晚变。已验证kit仅作数据，绝不从中提取或导入Python。

这是独立审阅启动后的有限调用边界检查，不能使尚未受信的Python启动过程自证安全，不是暂停C1受保护loader/自建CPython证明，也不防恶意root或验证进程内存遭修改。启动前人工来源/权限审阅仍必要。失败只保留已落盘材料，不清理、重试或标安装成功；MATERIALS_RETAINED及所有原false权限字段保持，G3的安装transient/独立收尾/快照与离机通道仍OPEN，G1/G2/G4及20项真实验收未完成。

新增15项测试定义，以真实临时文件、原OS锁和耐久读回覆盖成功材料保留、系统调用前置/五来源、每文件准确字节、main失败、目录库存/权限/链接/FIFO、持有期间文件/目录/anchor替换、晚变保留证据和公开CLI分发/拒绝apply。测试只模型化root身份、解释器flags/模块路径与固定anchor，夹具源码为惰性数据不执行；没有真实root安装、SSH或AWS。已完成Python3.10 AST/符号表、重复测试/空白及静态差异核对；MCP-workspace不运行lint/build/test，15项已提交[PR #3059](https://github.com/sanqin888/sanqinMVP/pull/3059)。初始head 7609b889 的[CI #7813](https://github.com/sanqin888/sanqinMVP/actions/runs/41068929792)默认Release运行1431项，发现1失败/1错误，不能记为通过：新增重放测试错误期待ReleaseContractError，实际create-only正确抛FileExistsError；新增CLI测试的GitHub模拟未接受token关键字。仅修测试为准确异常、重放零写/原件不变断言及接收token的模拟，生产实现不变；已推同PR重跑，修复后最终head `40a12ecc413735bca57c8fde613a82ca9d5f6dee` 已经[CI #7814](https://github.com/sanqin888/sanqinMVP/actions/runs/41070377603)SUCCESS（4成功/6范围跳过；两条Release各1431、Runtime1080、既有C1回归412），由[PR #3059](https://github.com/sanqin888/sanqinMVP/pull/3059)合并dev `e85fb8298e07f9ef0cbbfa0e99848cd242af1a4d`。

owner/依赖图已审阅，基线无变化；无新helper/unit/持久schema/依赖/业务迁移或第二应用state，17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持。下一步在同一G3范围接安装监督、原ID独立失败收尾和快照通道，不能把材料入口当安装完成。完整VM/数据库恢复实演继续交付后；更新前手动快照/内容核验、恢复材料及离机确认保留，生产未部署，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## D4执行前审计与固定隔离验收方案（文档已合并）

**D4_PLAN_MERGED_DEV / VM_NOT_BOUND / INSTALL_ADAPTER_OPEN / NOT_EXECUTED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

基于[PR #3057](https://github.com/sanqin888/sanqinMVP/pull/3057)合并dev `b3ec0a2e046ecf0467f0b7b81115533e78cff292` 创建 `docs/runtime-minimal-d4-readiness-20261030`，继续第三批内部D4执行前审计。新增[统一隔离验收方案](../runbooks/Runtime最小执行器D4隔离验收方案.md)，固定目标/准确来源、安装/发布/回退/中断的20个case、证据字段、停止条件及第四批生产材料；全部case仍NOT_RUN，源码CI不能替代现场结果。

核出四项实际前置：本次尚未绑定新的隔离VM；D1仍要求准确main发布来源，dev/PR CI不能冒充；首次安装的材料保留/完整安装/快照双帧与离机确认仍为私有调用链，该方案审阅时公开CLI仅pack/verify/plan（本地retain入口进度见最新节），尚无安装专用transient/独立失败收尾；六就绪端点含固定sanq.ca，隔离环境须证明实际路由，不能拿生产200补验收。普通发布release_task已有受控transient不代表初始bootstrap监督已接线，Python异常收束不能证明SIGKILL安全。

只读GitHub观察记录main@d3a896f32f1db71e49433f9e87bef534e27589bb与PR初始head6b8d1e77的发散元信息，不用compare文件清单作来源/完整性证明，实际晋级与材料准备前仍需重核。新VM应使用隔离凭据/数据与受审阅网络，不切生产DNS/业务，不假定AWS旧Blueprint可选、不自动创建计费资源。本批不合main、发布镜像或执行root/systemd/AWS/SQL操作。

方案明确下一步先交付既有bootstrap内有限的受控入口、manager关联、准确原ID独立收尾及快照实际通道适配，配合目标/材料/路由只读核查，再做真实写入验收。不新建常驻控制器、通用root launcher、CA/CAS或另一应用state；可复用现有私有函数作经审阅的一次性适配，不要求另造通用公开安装API；不以临时python -c/nohup绕过来源/目标、监督与通道检查。最后清marker后的未知状态仍按实际存在/不存在记录，不伪造围栏/冻结或成功回执。

本批仅文档与既有进度同步，无代码/CLI/schema/unit/依赖/测试变化，未运行项目测试或实际D4场景；完成差异、相对链接/固定case/源函数及边界静态审阅。D4方案已由[PR #3058](https://github.com/sanqin888/sanqinMVP/pull/3058) head `686a70f8ec2c2598ad6cd73189fb195b2e0d4a72` 经[CI #7811](https://github.com/sanqin888/sanqinMVP/actions/runs/41066304814)SUCCESS（文档范围：1成功/9跳过，未重跑Release/Runtime测试）合并dev `8f0b6f11a8b61b0f83a4888764e15b2da5642998`。owner/依赖图基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持。完整VM/数据库恢复实演继续交付后，更新前手动快照/内容核验、恢复材料/离机确认仍保留，生产未部署，不标restoreProven或MINIMAL_EXECUTOR_COMPLETE。

## D3 Mac固定目标薄入口（源码已合并）

**D3_MAC_ENTRY_MERGED_DEV / SOURCE_CI_VERIFIED / MAC_ACCEPTANCE_OPEN / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3057](https://github.com/sanqin888/sanqinMVP/pull/3057)最终head `6b8d1e77cfef23228160021b37779e4eed2a3c48` 经[CI #7809](https://github.com/sanqin888/sanqinMVP/actions/runs/41054754179)SUCCESS（4成功/6范围跳过；两条Release各1416、Runtime1080、既有C1回归412），已合并dev `b3ec0a2e046ecf0467f0b7b81115533e78cff292`，无需CI修复；无生产/AWS操作。

基于PR #3056合并dev `f957b3867b7a228eb336c310b2b4bcc586952110` 创建 `feat/runtime-minimal-mac-entry-20261030`。新增本地sanq-deploy.sh＋相邻sanq_deploy.py，复用VM现有collect_deployment_plan/release_task，不增加第二控制器/应用state，也不加入九VM helper、27项安装集合或17+Manifest。脚本经/bin/sh调用，固定系统/usr/bin/python3（CPython3.9+）及-I/-S/-B隔离，客户端只用标准库，仅普通Mac账户可发请求；--help可离线读取。无依赖包/VM权限变更或新sudoers。

固定读取账户数据库home下.sanq-deploy/：本人0700真实目录，只能有target、known_hosts、identity三个本人0400/0600普通单链接文件。target为单行小写DNS/规范IPv4，known_hosts只接受sanq-runtime别名的一份Ed25519公钥；身份私钥只核元数据，由SSH读取。主机key必须由操作者先独立核指纹，客户端不扫描/接受/更新key，也不自动创建、修权限或清理文件；真实生产key与Mac配置未核实，不填造值。原FD/路径与完整指纹在连接前后重核，拒绝同字节替换/额外成员；不从HOME环境、当前目录或命令参数选目标。

仅允许plan/show-plan/show-sql/apply/status/logs及独立回退审阅/查询/提交固定操作。SHA/plan-id/SQL与兼容摘要均严格hex，拒绝缩写/重复选项、任意host/user/port/key/path/命令及VM内部run/cleanup。apply必须--confirm-release，有SQL时仍由VM要求该计划准确SQL摘要；rollback须独立--confirm-rollback及准确compatibility摘要。固定远端cd到/opt/sanq/runtime，再非交互sudo执行固定Python及两个既有helper之一；只有固定词元和验证后的hex进入远端shell，不重新选latest、不运行反向SQL。

固定/usr/bin/ssh、ubuntu:22、空配置、严格单alias/Ed25519主机验证；禁默认known_hosts、密钥更新、代理、转发、PTY、复用与本地命令。最小环境不传shell/Python/DYLD/askpass注入，仅可保留本人真实agent socket且不转发。单次连接、无stdin/新进程组，stdout4MiB/stderr64KiB，完整收集并核UTF-8/控制字符与本地原件后才开始输出；普通show/logs60秒、计划与任务/状态900秒，超限/未知不自动重连或重提。捕获本地信号并还原处理，异常只尽力结束本地SSH，不发远端stop/cleanup/恢复。SSH255、超时或客户端中断不能推断VM任务停止；重连查询原plan-id；若计划响应中断尚未收到ID，先在VM只读核查留存计划，不猜latest或自动重试。

TASK_QUEUED、SSH退出0、READY或unit success均不由客户端升级成ACTIVE/安装成功；唯一业务状态和实际结果仍由VM核验。客户端不保存发布成功旗标，回退查询使用status-rollback；计划准备是同步审阅，已提交发布仍由既有transient service脱离SSH运行。操作合同、本地三文件与待验收项见[Mac入口说明](../runbooks/Runtime最小执行器Mac入口.md)；runbook内部另提供官方OpenSSH手册来源，不把当前手册语义当目标Mac实测。

新增26项测试定义，覆盖固定命令/独立确认/摘要与注入/缩写/重复拒绝；真实本地文件、权限/链接/FIFO/同字节替换、主机key、私钥不读及最小环境/agent；仅用本地管道子进程模拟SSH输出/UTF-8/255/超时/漂移，不连接SSH/生产；另核本地profile、提交不冒充ACTIVE、信号恢复、非Mac/root拒绝及带空格路径/恶意搜索路径与同目录stdlib阴影模块下的shell入口。Python3.9源码与3.10测试AST、嵌套符号、重复测试/空白及读回静态核对完成；MCP-workspace未运行lint/build/test，上述26项已随最终head两条Release各1416项通过CI，真实Mac仍未验收。

下一步先CI验证Mac批，再进行D4统一隔离安装、真实Mac往返、正常发布及失败冻结验收。生产未部署，完整恢复演练按用户决定继续交付后；更新前手动快照/内容核验、恢复材料及离机确认保留，不伪改restoreProven。owner/依赖图已审阅、基线无变化；无业务schema/迁移，17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 耐久完成审计与最后维护交接（源码已合并）

**D2_INSTALLATION_COMPLETION_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3056](https://github.com/sanqin888/sanqinMVP/pull/3056)最终head `863348bd91df7b6e7178c199681e74495fe1f5db` 经[CI #7807](https://github.com/sanqin888/sanqinMVP/actions/runs/41043711822)SUCCESS（4成功/6范围跳过；两条Release各1390、Runtime1080、既有C1回归412），已合并dev `f957b3867b7a228eb336c310b2b4bcc586952110`；仅修复下述重放测试peer夹具，无生产/AWS操作。

基于PR #3055合并dev `022b4590bde7fe27a3c28a05a232ecd042670614` 创建 `feat/runtime-minimal-installation-completion-20261030`。新增私有_complete_installation及严格原生bool前置，必须在同一新鲜完整安装调用、原job/plan两锁内，走完工具/永久门禁/API、原三应用ID就绪及准确原策略恢复，才进入完成交接。原策略恢复入口仍保留marker，无公开apply、磁盘resume或新生产许可。

新增固定installation-runs/<installationId>/completion.json：root:root 0600普通单链接、≤16KiB规范JSON、create-only。独立kind sanq-minimal-executor-install-completion-prepared，schemaVersion严格整数1，准确16字段；绑定原intent/writers、恢复归档/回执、快照核验/离机回执、原marker及本次最终工具/门禁/应用/策略/就绪结果的八个SHA256，另含installationId/UTC审计时间。phase固定PREPARED_BEFORE_MARKER_CLEAR，installationComplete/canExecute/restoreProven严格false：它记录清marker之前已核准备事实，不单凭记录存在宣称安装完成，不形成第二份应用current/previous权威或续跑许可。

沿既有受限FD原语先核容量、独占创建、处理短写、文件fsync/目录fsync、规范字节与身份读回，再只在本次owned_records登记。所有后续owned及namespace退出核对均包含准确完成记录和原件摘要；同名残件、部分/未知写入、晚变或错误绑定均保留并阻断，不覆盖、截断、清理或重试。

最后只移除本次准确maintenance/active.json。原marker在初始登记后钉完整指纹；清理前持打开FD，持续核原目录/锁/记录与全部现场、准确规范字节及FD/路径完整身份，拒绝同字节替换和未知成员。独立≤300秒完成预算贯穿最终来源复核、记录持久化、清理及清理后复核，不因fresh_context更新内部命令预算而延长完成预算。unlink成功才在本栈记录marker_cleared，随即目录fsync、空目录/身份读回，再完整核来源与现态；只有本次已知删除后，owned检查才允许maintenance为空。原入口仍严格要求marker存在。

全部成功、命名空间/原目录退出核对无误才返回INSTALLATION_COMPLETE与installationComplete/maintenanceMarkerCleared/completionRecordDurable=true，requiresInstallationCompletion=false；canExecute/recoveryReady/restoreProven仍false。startupFenceConfirmed改为false，临时门禁另标PRE_PERMANENT_GATE_HANDOVER历史观察，不把清marker之后描述为仍被启动围栏阻断。唯一应用state、原DB对象和所有保存原件不回写，三个永久门禁文件保持；记录自身仍是清理前的惰性审计，不将其false字段当当前业务状态。

任何可捕获失败继续对准确原三ID尽力禁重启/逆序stop，结果仍FENCE_UNCONFIRMED，不因发命令就宣称冻结已证明。unlink/目录fsync或清理后核对未知时不重试删除、不重造marker、不改完成记录为成功，准确保留实际存在或不存在状态；永久围栏可能已解除，必须据实人工审阅，不能声称marker一定保留。SIGKILL/主机故障/真实持久性及启动放行、备份/正常发布仍归D4统一隔离验收，当前私有源码能力未部署。

新增20项测试定义，覆盖严格惰性格式/规范/摘要/类型、真实临时文件create-only/权限、原marker身份、截止/同字节替换/未知删除/目录同步失败/重现marker、同锁且策略及六端点后才登记、旧入口隔离、记录未知/晚变/末尾来源故障和清理后异常收束，以及磁盘记录不能重放和开关前置。Python3.10 AST/嵌套全局符号/重复定义/空白与差异静态核对完成；MCP-workspace未运行lint/build/test，本批[PR #3056](https://github.com/sanqin888/sanqinMVP/pull/3056)初始head 4209717d 经[CI #7806](https://github.com/sanqin888/sanqinMVP/actions/runs/41041996642)默认Release发现1项新增夹具失败（1390项运行，不能记为通过）：第二次安装已在预检拒绝，但模拟快照peer仍在等待。修复仅将该次重放探测改为不启动peer，任何快照交换/应用启动重放仍直接使测试失败，并补核原完成记录和已清marker保持；生产逻辑不变。修复已随最终head两条Release各1390项通过CI，真实安装仍未执行。

本批仅新增同bootstrap内部完成审计格式/私有接线，无新helper/unit、依赖包、业务schema/迁移或第二应用state。下一步推进Mac薄入口及D4统一安装/正常发布/失败冻结验收；完整恢复演练按用户决定继续交付后。已审阅，owner/依赖图基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 准确原重启策略恢复（源码已合并）

**D2_RESTART_POLICY_RESTORE_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3055](https://github.com/sanqin888/sanqinMVP/pull/3055)最终head `445a0add05c3c51615adfa66a53729de6a0cd98e` 经[CI #7804](https://github.com/sanqin888/sanqinMVP/actions/runs/41003961731)SUCCESS（4成功/6范围跳过；两条Release各1370、Runtime1080、既有C1回归412），已合并dev `022b4590bde7fe27a3c28a05a232ecd042670614`，无需CI修复；无生产/AWS操作。

基于[PR #3054](https://github.com/sanqin888/sanqinMVP/pull/3054)合并dev `c68618f6b20a8096ab9fb35375b39c060dc4507d` 创建 `feat/runtime-minimal-restart-policy-restore-20261029`。新增私有_restore_installation_restart_policies及原生bool前置，只在原两锁/同一完整新鲜安装调用中，工具与永久门禁/API核验、原三ID启动、实际绑定和六端点就绪均通过后，才恢复保存的准确原重启策略。旧应用验证入口仍止于restart=no，不收养磁盘进度或回执为resume许可。

固定私有Docker update客户端仅接受writers原记录中的api→ubereats-worker→web完整ID；策略只由原件生成，保留no、always、unless-stopped及on-failure的准确MaximumRetryCount（含0），不从参数指定新策略。独立模式不能进入普通观察白名单，不能与start、停写或gate API模式混用；复用root、固定Unix端点、最小环境、无stdin、客户端进程组、≤30秒/有界输出及准确ID回复校验。超时/未知不重试。原策略已经no的角色只核对，不多发一次update。

本轮内存restoredPolicies只登记明确回复的完成角色：已完成件必须准确等于原策略，未完成件仍须restart=no；任何提前恢复、错误/无效读回、完成件晚变或集合类型/阶段不符均拒绝。旧观察和无恢复进度的应用核验继续严格要求全部no。每步持续核同原ID/image/配置/挂载、新启动时间/计数、健康、DB原对象与网络绑定、工具/权限、门禁、原件/锁、恢复材料和存储；不得为恢复策略接受一次新的容器重启。整个恢复与恢复后HTTP复核共享独立≤300秒预算，不在循环中续期，最后完整核来源。

全部角色成功后，六个既定本机/公网GET端点再次全部200，才返回ORIGINAL_RESTART_POLICIES_RESTORED_MAINTENANCE_ACTIVE。restartPoliciesRestored=true，requiresRestartPolicyRestoration=false、requiresInstallationCompletion=true；writersRestartInhibited按准确原策略计算，通常false，原策略全no则仍true。当前原策略和恢复后就绪结果单独返回，不回写writers/intent、历史生命周期或应用current/previous权威；installationComplete/canExecute/recoveryReady/restoreProven仍false，维护marker和永久门禁保持，尚无耐久完成记录或清marker。

任一更新可能已生效后发生错误，继续使用既有应用所有权保护，在独立有界预算内尽力对保存原ID禁重启再逆序stop，某项未知仍尝试其余对象；不操作替代ID/DB，不自动恢复策略、重放安装或回盘。最后仍FENCE_UNCONFIRMED，不因发出命令宣称停写已证明。成功恢复策略后，运行中的Docker可按原策略重启容器，因此该阶段不能继续描述为全局restart抑制；SIGKILL/主机故障的真实监督与冷启动行为仍待D4统一验收，当前私有能力未部署。

新增19项测试定义，覆盖四种策略/计数与准确argv、私有模式隔离、准确回复/未知不重试、顺序与原件/生命周期不变、原no跳过写入、未完成策略不收养、无效进度、no-op读回、部分恢复/完成件漂移/应用重启、恢复后503、截止/阶段/重放拒绝、同锁且先就绪、旧入口隔离及末尾来源失败收束。Python3.10 AST/符号/差异及读回静态核对完成；MCP-workspace未运行lint/build/test，上述19项已随最终head两条Release各1370项通过CI，真实安装仍未执行。

本批为同bootstrap内部原子增量，无新helper/unit、公开apply、持久阶段文件、业务schema/迁移或第二应用state。下一步做耐久安装完成记录与最后清marker，再推进Mac薄入口及D4统一安装/发布/失败冻结验收；完整恢复演练继续列交付后。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 原应用ID启动与就绪核验（源码已合并）

**D2_OLD_APPLICATION_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3054](https://github.com/sanqin888/sanqinMVP/pull/3054)最终head `260dc1db8a7aa410b98c563213e0861bc914ceba` 经[CI #7802](https://github.com/sanqin888/sanqinMVP/actions/runs/40983785449)SUCCESS（4成功/6范围跳过；两条Release各1351、Runtime1080、既有C1回归412），已合并dev `c68618f6b20a8096ab9fb35375b39c060dc4507d`，无需CI修复；无生产/AWS操作。

基于[PR #3053](https://github.com/sanqin888/sanqinMVP/pull/3053)合并dev `86f2c572d332ebee837477561ae87ef75107169d` 创建 `feat/runtime-minimal-old-application-20261029`。新增私有_verify_installation_old_application及原生bool完整前置：沿同两锁/准确新鲜调用，在工具写入、永久门禁加载及已安装guard API核验后，才进入保存原ID的应用启动/就绪阶段。旧API/交接/工具写入入口默认不启动应用；无公开apply、磁盘resume、容器重建/镜像切换或DB启停。

固定新增私有Docker start客户端，只允许原writers记录中的api→ubereats-worker→web三个完整ID；独立模式不进入普通观察白名单，也不能与其他变更模式混用。继续root、默认Unix端点、最小环境、无stdin、独立客户端进程组与≤30秒有界输出；命令回复必须准确对应ID，不把超时当失败后重试。整个启动/等待/HTTP阶段共享独立≤300秒预算，不在轮询中续期。

原writers.json、intent、快照/恢复包等原字节和身份始终保留。每件明确start回复后观察新StartedAt与RestartCount：时间必须合法且晚于保存的原生命周期，计数只接受0或原值，随后钉住本轮准确新值；不把原旧StartedAt继续冒充现态。全组继续核原四容器全集、ID/image/配置/挂载、端口/host设置、engine/卷和DB原生命周期；三个应用始终restart=no。只有本阶段正在等待的应用允许starting，DB及旧观察入口仍严格healthy；所有应用healthy后改为严格持续健康核验。

启动后复用实际环境/DB URL/镜像与Compose核验。网络ID/子网/网关、DB原端点及各角色ID/aliases须保持；只允许已启动原应用形成新的合法端点/IP，并将本轮完整绑定固定到后续复核。随后六个既定本机/公网GET端点必须全部200；每步继续owned原件/锁、工具/权限、门禁、配置、DB历史/存储及材料复核，末尾再完整核来源。启动可产生营业写入；失败只处理原ID并保留实际数据，不据旧快照自动回盘。

任何首次start尝试后的可捕获异常（包括健康/HTTP/原件/最终来源和退出核对失败），均用独立≤300秒预算尽力对原三个ID先禁重启、再逆序stop；不重新发现/操作替代ID或DB，某一命令未知仍尝试其余对象。同一调用的内外层所有权保护最多发起一组收束：主体异常在原锁内处理，目录/锁退出错误另有外层兜底。最后始终FENCE_UNCONFIRMED，不因发出stop就宣称停止已证明，不自动重放或清理标记。SIGKILL/主机故障无法由Python异常处理兜底；新入口仍为私有能力，其真实监督/中断/冷启动行为留D4统一验收，不标记已验证。

成功仅为OLD_APPLICATION_READY_RESTART_INHIBITED：oldApplicationVerified/writersRestartInhibited=true、writersFrozen=false；requiresApplicationVerification=false、requiresRestartPolicyRestoration=true，installationComplete/canExecute/recoveryReady/restoreProven仍false。应用运行在原ID/原镜像上，维护marker与三个永久门禁仍保留，尚未恢复原restart策略、写耐久完成记录或清marker。顶层旧主机事实继续标PRE_INSTALLATION_INTENT，历史frozenWriters另标PRE_APPLICATION_RESTART，当前生命周期/绑定摘要在本阶段单独返回。

新增21项测试定义，覆盖私有argv/准确回复、原件与新生命周期分开、旧观察严格性、计数/时间/策略晚变、starting边界、镜像/配置/挂载/DB漂移、应用新网络端点与原DB限制、健康等待/固定HTTP、部分/未知启动与独立收束预算、同锁且API后启动、旧入口隔离、503/配置/末尾来源错误和原生开关。Python3.10 AST/符号/差异及读回静态核对完成；MCP-workspace未运行lint/build/test，上述21项已随最终head两条Release各1351项通过CI，真实安装仍未执行。

本批为同bootstrap内部原子增量，无新helper/unit、持久阶段票据、业务schema/迁移或第二应用state。下一步在同流程恢复准确原策略、耐久完成记录与最后清marker，再推进Mac薄入口及D4统一安装/发布/失败冻结验收；完整恢复演练继续交付后。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 已安装门禁API与启动拒绝核验（源码已合并）

**D2_INSTALLED_GATE_API_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3053](https://github.com/sanqin888/sanqinMVP/pull/3053)最终head `b3c8b4c9ed1883078bad9a79890c9abb4b6563e9` 经[CI #7800](https://github.com/sanqin888/sanqinMVP/actions/runs/40936263813)SUCCESS（4成功/6范围跳过；两条Release各1330、Runtime1080、既有C1回归412），已合并dev `86f2c572d332ebee837477561ae87ef75107169d`。两次CI修复仅对齐临时fixture路径/命令/模板，并用事件同步模拟快照的完整写出顺序（另补1项回归）；未放宽运行源码或CI门禁，无生产/AWS操作。

基于[PR #3052](https://github.com/sanqin888/sanqinMVP/pull/3052)合并dev `1ad9775578bff42d79a95d57b1abea3f37a68b9c` 创建 `feat/runtime-minimal-installed-gate-api-20261029`。新增私有_verify_installation_permanent_gate_api，沿原两锁/同一完整新鲜安装调用，在27项工具写入与三永久门禁文件/manager属性交接全部核对后，再执行准确已安装guard的只读API；新原生bool依赖完整handover。旧观察/工具写入/门禁交接入口默认不执行该API，不接受磁盘回执或resume。

maintenance_guard新增兼容只读命令check-installation-fence：要求root，调用既有_installed_gate核固定helper/drop-in、三个实际加载属性和Docker live-restore/Swarm，再核私有维护目录仅有本次规范四字段安装marker、0600/原件身份，实际调用check_startup并要求其阻断，最后重读标记。只返回八字段规范JSON（版本/kind/安装ID/marker摘要/门禁已查/启动已拒绝/两个false许可），不解析该marker为普通发布维护记录，不修改标记或取得安装执行权。旧check-startup/status和daemon/backup固定命令保持，命令不可启动/解冻/恢复业务。

bootstrap仅在独立私有client模式下允许固定/usr/bin/python3 -E -S -B -X pycache_prefix=/dev/null及固定已安装脚本/只读命令；普通观察白名单仍不接受它。忽略Python环境/站点加载，禁写pyc并把缓存前缀指向不可作目录的/dev/null，避免读取既有目标字节码；不导入交付kit或未完成/混装工具。复用原root/默认Docker端点、最小环境、无stdin、独立客户端进程组、≤30秒/总输出预算及未知结果不重试；子命令每项观察≤5秒且完成后核≤64KiB。真实系统Python加载/权限与文件系统行为仍待统一安装验收。

API前后继续原owned记录/锁、全部工具字节与权限/完整身份、门禁、原冻结对象、DB/存储、配置和快照材料复核，结束再完整核来源。父进程只接受≤4096字符、准确八字段/原生类型/规范字节的报告，安装ID和marker摘要必须与原intent重算一致；错报告、输出异常、子进程结果未知或任何晚变均沿FENCE_UNCONFIRMED保留实际文件和冻结，不清理/回滚/重放。报告摘要仅为本轮内存事实，不持久化新票据。

成功止于PERMANENT_GATE_API_VERIFIED_FENCED：permanentGateApiVerified/startupDenialObserved/installedToolPermissionsRechecked=true，requiresInstalledGateApiVerification=false；requiresApplicationVerification=true，installationComplete/canExecute/recoveryReady/restoreProven仍false。尚未启动原三应用、恢复restart策略、写耐久完成记录或最后清marker；原DB对象及业务state保持，完整恢复演练按用户决定留到交付后。

新增19项API等测试定义，CI修复另补1项管道时序回归，覆盖实际guard函数和临时文件/主机模型、三unit/属性/权限/链接、缺失/异类/额外marker、原生类型与晚变、只读CLI/错误不回显、严格报告绑定/规范性、上下文与截止、私有argv隔离、同锁且加载后调用、旧入口隔离、未知结果不重试及工具晚变。完成Python3.10 AST/符号/差异及读回静态核对；MCP-workspace未运行lint/build/test，上述测试已随最终head两条Release各1330项通过CI，真实安装仍未执行。

本批为同一交付源内的内部原子接线及兼容只读入口新增，无新helper/unit、公开安装apply、持久阶段文件、业务schema/迁移或第二应用state。下一步验证旧应用与原策略，再做耐久完成记录及最后清marker，随后Mac薄入口和D4统一安装/正常发布/失败冻结验收；真实恢复演练另列交付后。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 永久门禁文件与加载交接（源码已合并）

**D2_PERMANENT_GATE_HANDOVER_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3052](https://github.com/sanqin888/sanqinMVP/pull/3052)最终head `d4ece6f7bfebc8411f23f3748e72f8ed8168aa70` 经[CI #7796](https://github.com/sanqin888/sanqinMVP/actions/runs/40930009710)SUCCESS（4成功/6范围跳过；两条Release各1310、Runtime1080、既有C1回归412），已合并dev `1ad9775578bff42d79a95d57b1abea3f37a68b9c`，无需CI修复；无生产/AWS操作。

基于[PR #3051](https://github.com/sanqin888/sanqinMVP/pull/3051)合并dev `ef74c0c0b299d014a50f1624f2e41c557e53a208` 创建 `feat/runtime-minimal-permanent-gate-handover-20261029`。新增私有_handover_installation_permanent_gates，沿原两锁/新鲜完整安装调用，在27项工具全部读回后继续同三个固定drop-in的永久文本与manager加载交接。新原生bool必须依赖完整工具写入链；旧工具写入入口仍止于临时拒绝门禁，不接受磁盘回执/resume或公开apply。

固定顺序为docker.service→docker.socket→sanq-backup.service：核准确临时原件和目录身份，按源校验过的固定DROPINS文本，以同目录独占.sanq-install-gate.pending暂存、短写、root:root/0644、文件fsync/读回、原件/现场重核、单文件rename、目录fsync及最终读回替换；socket文本相同只核对，不换inode。维持原5GiB余量/独立300秒预算，临时和永久拒绝文本交替期间维护marker始终保留。失败保留实际新旧文件/pending和冻结，不自动清理、回滚或重放。

原systemd全组parity在私有handover进度存在时核每件原/目标/本次pending及目录清单：完成件钉本次完整身份，未写件仍钉原件，只有当前件允许明确中间状态。每步继续原冻结对象、DB/卷/存储、工具全组、配置/私有证据及原unit/非本轮override核对。文件交接期间只允许三个相关unit的NeedDaemonReload暂为yes/no，实际有效ExecStartPre仍须是原固定false；全部文件成功后只调用一次daemon-reload，随后必须NeedDaemonReload=no、唯一固定DropInPaths、准确Python/guard argv且不忽略错误。任何缺失/额外命令、加载旧值、未知reload或其他manager/磁盘漂移均阻断，不凭文件存在宣称已加载。原无handover调用仍使用既有严格临时门禁核验。

成功止于PERMANENT_GATES_LOADED_FENCED：permanentGatesLoaded/permanentGatePropertiesObserved=true并返回准确文件及属性摘要；permanentGateApiVerified/installationComplete/canExecute仍false，requiresInstalledGateApiVerification/requiresApplicationVerification=true。尚未调用新guard的完整_installed_gate/API验收，未启动旧应用、恢复restart策略、清marker或登记安装完成；该“加载”只表示固定磁盘文本和实际查询属性匹配。原三应用仍停写，DB保持原对象，restoreValidationDeferred=true/restoreProven=false；完整恢复演练继续交付后，不另作为本阶段前置。

新增19项真实临时文件/主机模型与数据测试，覆盖同锁/完整工具后顺序、两次阶段各自reload、旧入口隔离、部分替换/同步/rename失败、socket原inode、reload成功但属性未变/结果未知/仍需reload、严格命令/额外override、完成件/目录/工具晚变、阶段内无Git请求、拒绝重放及截止。Python3.10 AST/符号/差异及读回静态核对完成；MCP-workspace未运行lint/build/test，上述19项已随最终head两条Release各1310项通过CI；真实PID1/冷启动/文件系统行为未验收。

本批为同bootstrap私有交接/返回字段的原子增量，无新helper/unit、CLI、磁盘阶段记录、业务schema/迁移或第二应用state；只新增三固定unit目录下的pending中间件命名。下一步在同一流程核已安装guard/API及权限，验证旧应用和原策略，再做耐久完成记录与最后清marker，随后补Mac薄入口；完整恢复演练仍列交付后待办。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 原持锁事务接入工具写入（源码已合并）

**D2_OWNED_TOOL_WRITES_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3051](https://github.com/sanqin888/sanqinMVP/pull/3051)最终head `4b0d426ab7401043290f9469b8703d26e1057be2` 经[CI #7794](https://github.com/sanqin888/sanqinMVP/actions/runs/40924109819)SUCCESS（4成功/6范围跳过；两条Release各1291、Runtime1080、既有C1回归412），已合并dev `ef74c0c0b299d014a50f1624f2e41c557e53a208`，无需CI修复；无生产/AWS操作。

基于[PR #3050](https://github.com/sanqin888/sanqinMVP/pull/3050)合并dev `a31f032511d09f77a087858f07dcf4c49460f158` 创建 `feat/runtime-minimal-owned-tool-writes-20261029`。新增私有_write_installation_tools，沿原两锁/完整预检/意图和临时门禁/原ID停写/恢复包/活跃快照核验及机外ack耐久确认的同一调用栈接入27项工具写入。新原生bool只允许完整确认链，旧观察、确认和其他入口默认不写工具；无导入批准、磁盘resume或公开apply CLI。

按原交付源重算写集、核现场后，固定旧目录FD和目录清单，在独立300秒写入预算内顺序处理九helper、原17和最后的准确Manifest，复用已合并单文件耐久原语。写入前拒绝任何既有.sanq-install-残件。源码/准确发布证明在写入阶段前后完整核验；逐文件回调保留原件/锁、冻结对象、DB历史/存储、门禁、配置及恢复材料复核，不在每个文件回调里重复全部Git网络请求。

新增只在本调用栈内持有的进度审计：已完成成员核目标准确字节和本次原语返回的完整身份；未写成员仍核原件/原身份或准确不存在；仅当前写入成员可处于原件/目标及准确pending的受限状态，最终每件再读回。固定目录路径和身份重核，目录成员只允许本轮已创建helper和当前pending；额外文件、原件/已写文件晚变、父目录替换、门禁/私有证据漂移均拒绝。该审计返回实际当前文件事实，不假装原Runtime仍未变；原全组观察明确observationTiming=PRE_INSTALLATION_INTENT，新文件事实在toolFiles单独返回。原只读白名单保持，仅新私有工具读者增加固定pending原件读取。

成功止于TOOL_FILES_WRITTEN_FENCED：toolFilesWritten/snapshotMaterialsConfirmed=true，仍保留临时拒绝门禁、维护marker、原三应用停写及restart=no；permanentGatesLoaded/installationComplete/canExecute为false，不启动业务或清marker，不执行新工具。restoreValidationDeferred=true/restoreProven=false，继续2026-10-29用户决定，不以完整恢复演练阻断交付；snapshotAvailable及独立AWS来源/可信时间旧flag不被伪改为true。

新增19项真实临时Runtime文件与主机模型测试，覆盖同锁且两份回执之后才写、27项顺序/准确目标、旧入口隔离、错ack/源失败、原配置/DB/临时门禁保持、部分失败与拒绝重放、残件/未知文件、已写/未写/配置/存储/回执漂移、目录替换、文件循环无Git请求和开关前置。Python3.10 AST/符号/差异及准确读回静态审阅完成；MCP-workspace未运行lint/build/test；上述19项已随最终head两条Release各1291项通过CI。真实安装与性能/文件系统/进程验收未执行。

本批是同bootstrap内部原子接线/私有返回新增，无新helper、unit、CLI、磁盘阶段文件、业务schema/迁移或第二应用state。进度仅为本次调用的内存事实，返回或中断均不产生续跑权；故障保留现有安装原件、临时门禁和实际新旧文件/pending，不自动回滚。下一步在同一流程继续永久门禁交接、旧应用核验和最终安装完成，再完成Mac入口；完整恢复演练仍列交付后待办。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无生产/AWS/root安装/DB操作。

## D2 工具写入清单与耐久文件原语（源码已合并）

**D2_TOOL_FILE_WRITE_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

本批[PR #3050](https://github.com/sanqin888/sanqinMVP/pull/3050)最终head `aed624ff78d1023ad92989e14a6306f0332b572d` 经[CI #7792](https://github.com/sanqin888/sanqinMVP/actions/runs/40920524877)SUCCESS（4成功/6范围跳过；两条Release各1272、Runtime1080、既有C1回归412），已合并dev `a31f032511d09f77a087858f07dcf4c49460f158`，无需CI修复；无生产/AWS操作。

2026-10-29用户明确要求“恢复验证等交付之后抽空再做”。据此将新Lightsail完整快照恢复、PG/WAL/业务内容对照、仅机外取得和恢复适用范围验收移入交付后待办；不再阻断本项目源码推进或作为首版完成条件，也不记为PASS。恢复研究/已合并材料保留，restoreProven保持false。更新前准确手动快照available核验、旧工具/配置恢复材料保存及机外索引确认仍属于安装前置；安装/正常发布/失败冻结自身的验收继续按原交付范围执行。历史章节中“真实恢复通过后才能交付/RECOVERY_READY”的前置关系由本节调整，以SNAPSHOT_MATERIALS_READY表示安装材料就绪，与实际恢复证明分开。

基线为[PR #3049](https://github.com/sanqin888/sanqinMVP/pull/3049)合并dev `d7798ab48726574f47b04529a8ddcdf3c30c8e00`；其最终head `7062c657ed79c93f9fe1a3759204df23c166e5b2` 经[CI #7790](https://github.com/sanqin888/sanqinMVP/actions/runs/40909418492)SUCCESS（4成功/6范围跳过，两条Release各1244、Runtime1080、既有C1回归412）。本地分支 `feat/runtime-minimal-install-write-plan-20261029`。

私有_installation_tool_write_set复用exact main/归档/Git来源和原工具差异审计，再核完整18项旧观察的原字节/metadata；返回固定27项顺序清单及单独私有目标字节：先九helper独占创建，原17按批准范围替换或只核对，最后写原目标归档的准确Manifest。只允许deploy_release.py/release_contract.py两项Runtime内容变化，保留旧文件模式；helper为0644。bootstrap不落入Runtime，永久三门禁另属后续阶段。清单只绑定来源/顺序/摘要/原身份，不是现场观察或授权，readyToInstall/canExecute仍false。

私有_write_installation_tool_member使用调用方已固定的父目录FD、原字节/完整身份及现场复核回调；固定允许路径、root身份、owner/mode/单链接、≤300秒预算和5GiB余量。未变成员只读核对；写入先独占固定pending文件，短写循环、权限/文件fsync与整件读回，重新核原文件及pending后发布。替换用单文件rename并同步父目录；helper用不覆盖的硬链接发布、同步目录、移除pending后再同步目录，最终核内容/模式/身份。每个目录/文件原语不是整个安装原子事务。失败保留实际旧/新/pending，不清理或自动回滚；pending存在时连“未变核对”也拒绝。未修改现有读取白名单，也不以该底层原语独立认证来源/路径、锁或门禁。

新增28项原件/真实临时文件与故障模型测试，覆盖固定清单/源变更、原Manifest字节及权限、独占创建、同步/rename/读回顺序、短写/零进展、残件/竞态、链接/晚变、容量/截止、失败保留及无目标代码执行。Python3.10 AST/符号/差异/读回静态审阅完成；MCP-workspace未运行lint/build/test；上述28项已随最终head两条Release各1272项通过CI。

本批仍为未接入现场事务的私有写入能力，现有安装入口不调用它。下一步在原两锁/同一owned流程、快照及机外确认后接逐项进度核验，再完成永久门禁、旧应用核验/完成交接和Mac入口；不能用导出的清单或随意回调发起生产安装。无新helper/永久unit、公开CLI、业务持久schema或第二应用state；仅新增固定pending中间件命名，后续owned清单须明确跟踪。已审阅，依赖图/基线无变化；17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持，无依赖/业务迁移或生产/AWS/root安装/DB操作。

## 文件写入原语与阶段边界

固定写集为九helper加原17和runtime-release.json共27项；不含bootstrap或三永久drop-in。生成器返回公开摘要与私有targets二元组，不输出源码字节；调用者不能把sourceAuthenticated当现场许可。旧Manifest允许保留实际合法格式，比较其规范内容对原归档，beforeSha256绑定实际原字节；新Manifest使用目标准确归档中的原字节，不重写ciRunId/publishRunId。原Runtime保留实际合法mode，helper创建为root:root/0644；源/目标变化越过两项工具范围时拒绝。

写入原语不打开生产根路径、不调用Docker/systemd/SSH或导入目标源码；它操作受信调用者固定的父目录FD。check_context必须由未来owned调用方核来源、原两锁/准确事务、目标/快照/机外材料、冻结门禁、应用配置/state等不变量，并核父目录仍对应准确固定路径。单凭FD inode相同不能认证其逻辑路径；普通回调/伪造dict不构成root安装入口。当前无现场调用方或公开apply命令，不影响现有观察/停写流程。

单文件先写同父目录固定.sanq-install-<basename>.pending（0600/独占/nofollow），写完恢复固定owner和目标mode，文件fsync、整件读回/身份核验，再核原目标和现场。替换仅限两Runtime工具及Manifest；未变成员只读，其他Runtime内容差异先转平台审阅。helper只能从原不存在创建，不收养既有同名文件。helper发布采用link的no-clobber语义及两次目录fsync；若中断在移除pending前，可能留下两个名字/链接数2，必须阻断并保留。已替换后目录fsync或晚期核验失败时可能已是新内容，不能自动重放或撤回。固定pending不随机换名绕过残件，任何既有pending都要求人工审阅。

文件耐久成功只返回TOOL_FILE_DURABLE/fileDurable，未变核对返回TOOL_FILE_UNCHANGED_VERIFIED；二者canExecute=false，不记录安装完成、不清维护标记、不恢复restart策略或开启业务。未来事务接线须逐项跟踪27目标、原件和可能pending，识别混装；在全部目标读回前不得调用已替换的工具或交接永久门禁。真实掉电/文件系统持久性仍需与安装自身验收区分，当前测试只覆盖临时文件及故障注入。

## D2 恢复数据库只读原始采集与比对（源码已合并）

**D2_RECOVERY_DATABASE_PROBE_MERGED_DEV / SOURCE_CI_VERIFIED / RESTORE_VALIDATION_DEFERRED / NOT_INSTALLED。**

最终[PR #3049](https://github.com/sanqin888/sanqinMVP/pull/3049)已由head `7062c657ed79c93f9fe1a3759204df23c166e5b2` 经[CI #7790](https://github.com/sanqin888/sanqinMVP/actions/runs/40909418492)全绿后合并dev `d7798ab48726574f47b04529a8ddcdf3c30c8e00`；两条Release各1244、Runtime1080、既有C1回归412通过。下文初次失败记录保留为历史。

本批已提交[PR #3049](https://github.com/sanqin888/sanqinMVP/pull/3049)。初次[CI #7789](https://github.com/sanqin888/sanqinMVP/actions/runs/40908506575)运行1244项Release测试，仅1项fixture失败：单行历史reverse不产生变化；同PR改为明确变更历史状态，保留原拒绝断言，未修改运行源码或CI门禁。修复后最终head的验证结果以该PR实际GitHub Actions记录为准。

基于[PR #3048](https://github.com/sanqin888/sanqinMVP/pull/3048)合并dev `ace53c9a6bf37563c44b203fa6c04aa89820e424` 创建 `feat/runtime-minimal-recovery-database-probe-20261029`。新增私有 `_capture_recovery_database_probe` 与纯数据 `_snapshot_recovery_database_review`：先重核独立新目标/原件，再通过已限定目标的只读端口执行原固定DB身份/迁移历史和存储查询各两次，保留四项准确argv、原始stdout/stderr及原生退出码。共享既有DB身份/历史校验器，原安装预检行为保持。

端口只接受固定查询和同一≤300秒截止时间，前后复核预算；输出每项stdout/stderr合计≤2MiB、stderr≤4KiB，完整规范采集≤8MiB。复核拒绝命令替换、顺序/数量/退出码/类型/摘要错配、前后漂移、源版本/身份/历史不符或默认表空间/配置路径越界。新容器ID必须独立指定，与源生命周期ID不要求相同；尚未通过真实Docker观察证明容器/镜像来源，不能只看SQL版本就宣称恢复成功。

成功仅为RECOVERY_DATABASE_TRANSCRIPT_MATCHED_EVIDENCE_REQUIRED / databaseTranscriptReviewed=true；readOnlyQuerySessionObserved只描述查询会话。端口目标认证、真实新主机、云隔离/血缘、DB镜像、完整集群/哨兵及持久内容仍未证明，恢复/安装/执行许可均false，五组真实证据保持OPEN。返回的raw为私有原件，不直接日志/输出；没有新增磁盘回执/SSH适配器/CLI，不接旧事务，不发HTTP或启停服务。真实调用方须先完成授权、新端点与容器绑定、隔离，并由端口所有者保留失败/中断的原始输出；本实现未实际访问恢复主机或声称已耐久保存。

新增23项回归测试，覆盖原始采集/严格复核、独立范围、固定查询/退出码、输入/输出预算、截止时间、源身份/版本/历史、前后漂移、默认表空间、无IO回放/秘密投影和断连不重试。完成Python3.10 AST/符号/差异/读回静态审阅；MCP-workspace未运行lint/build/test；实际执行与CI修复记录见本节PR说明。下一步在准确授权的新目标适配实际只读端口，补充真实Docker/主机/门禁与持久内容原件和D4统一恢复验收；当前不启用RECOVERY_READY。

本批为bootstrap同所有者内私有工具原子新增/校验器提取，无新helper/永久单元/持久schema/业务路径或第二应用state；已审阅，依赖图/基线无变化。17+Manifest/250/300、九helper/三永久模板及三组暂停研究保持；无依赖、业务迁移、生产/AWS/root安装或DB写入。

详细原件格式与真实端口边界见[恢复前置证据合同](Runtime最小执行器恢复前置证据合同.md)。

## D2 独立恢复实例目标绑定（源码已合并）

**D2_RECOVERY_REPLACEMENT_TARGET_MERGED_DEV / SOURCE_CI_VERIFIED / REAL_RESTORE_EVIDENCE_OPEN / NOT_INSTALLED。**

本批[PR #3048](https://github.com/sanqin888/sanqinMVP/pull/3048)最终head `41bba8678fa2d77b06a4b83f277ca9c29e00cd38` 经[CI #7787](https://github.com/sanqin888/sanqinMVP/actions/runs/40903776855)SUCCESS（4成功/6范围跳过；两条Release各1221、Runtime1080、既有C1回归412），已合并dev `ace53c9a6bf37563c44b203fa6c04aa89820e424`，无需CI修复；无生产/AWS操作。

基于[PR #3047](https://github.com/sanqin888/sanqinMVP/pull/3047)合并dev `91c242aa1b0b8b488e4943d134d15cb9ca7f5563` 创建 `feat/runtime-minimal-recovery-replacement-target-20261029`。私有 `_snapshot_recovery_replacement_review` 复用原件材料审计重算basis，将新目标输入与独立传入的八项预期上下文逐项核对；拒绝源实例ARN、源名称或源SSH路由复用。目标限原账户/区域、单系统盘及原容量；设备名和同区域可用区可以变化，不能把源机物理身份直接套到克隆机。

恢复目标使用严格规范输入封装，保留原目标JSON的准确字节及摘要，复用既有实例/SSH/磁盘校验。它是数据核对入口，不接受PASS，不连接SSH、查询AWS、执行主机命令或写磁盘，不接回原安装事务。克隆可保留原SSH公钥；相同指纹既不证明新目标正确，也不是拒绝克隆的依据，须在准确新实例上独立核对。云来源、快照到新实例的实际血缘、启动前隔离和新主机观察均未证明，全部恢复/安装/执行许可保持false。

新增19项回归测试，覆盖独立上下文/原件/索引/basis错配、源实例与路由误用、跨账户/区域、规范输入和预算、单盘容量、克隆公钥/设备身份、原件来源不可用、无IO/命令和无秘密回显。Python3.10 AST/符号/最终差异静态审阅完成；MCP-workspace未运行lint/build/test；上述19项已随最终head两条Release各1221项通过CI。下一步按准确新目标实现只读原始证据采集与比对，真实D4证据和授权仍待落实，不能提前晋级RECOVERY_READY。

本批为bootstrap同所有者内新增私有能力，无新helper/永久单元/持久记录/公开CLI或第二应用state；已审阅，依赖图和基线无变化。17+Manifest/250/300、九helper/三永久模板和三组暂停研究保持；无依赖、业务迁移、生产/AWS/root安装或DB操作。

详细输入与真实采集边界见[恢复前置证据合同](Runtime最小执行器恢复前置证据合同.md)。

## D2 恢复材料关联审计与证据合同（源码已合并）

**D2_RECOVERY_MATERIAL_REVIEW_MERGED_DEV / SOURCE_CI_VERIFIED / REAL_RESTORE_EVIDENCE_OPEN / NOT_INSTALLED。**

本批[PR #3047](https://github.com/sanqin888/sanqinMVP/pull/3047)最终head `bc67365544f8d8e5dcaf13ee00eed3abf5d6e25e` 经[CI #7785](https://github.com/sanqin888/sanqinMVP/actions/runs/40900423458)SUCCESS（4成功/6范围跳过；两条Release各1202、Runtime1080、既有C1回归412），已合并dev `91c242aa1b0b8b488e4943d134d15cb9ca7f5563`，无需CI修复；无生产/AWS操作。

基于[PR #3046](https://github.com/sanqin888/sanqinMVP/pull/3046)合并dev `335cb5b1a117716f993b22e3dcec03edda12d1b6` 创建 `feat/runtime-minimal-recovery-material-review-20261029`。本批新增[恢复前置证据合同](Runtime最小执行器恢复前置证据合同.md)和私有 `_snapshot_recovery_material_review`：将机外index与快照拍摄前intent/writers/恢复二件关联，强制原目标/存储成员及整体来源/范围审计，核准确摘要、ID、source/retention、账户/区域/原实例、观察与应用绑定。既有VM确认流程在确认回执保存后调用，并再次复核现场；未新增磁盘记录、阶段开关或公开入口。

独立审计不要求晚于快照生成的snapshot-review/offhost回执，避免故障时依赖不可能在快照中的材料。index的review hash只是保留元数据，postSnapshotReviewDigestRecomputed=false；快照定位仍属于操作者保留的机外index，不视为云签名认证。输出原机basis/规范摘要（≤16KiB），包括source/应用、DB镜像ID/版本/迁移历史、Docker平台/系统Python、固定持久路径和原件摘要；它们不是新恢复机的已验证观察，也不能机械比较新机实例ID、设备/inode等易变身份。

成功只表示RECOVERY_MATERIALS_BOUND_EVIDENCE_REQUIRED / materialBindingsReviewed=true；恢复一致性、隔离替代实例门禁、完整集群、持久内容/Runtime和仅机外取得材料五组实际证据仍OPEN。requiresIsolatedRestoreEvidence/requiresHostRecheck为true，restoreProven/snapshotAvailable/recoveryReady/readyToInstall/canExecute/authorizedToMutateProduction保持false。当前无消费手填PASS/恢复结果的schema或晋级路径；hash自洽、available、只读SQL会话或CI均不替代真实恢复。

新增17项原件/主机模型与数据测试，覆盖不需要晚生成回执、原件摘要与source/retention/目标错配、自洽旧范围降级、来源不可用、输入/输出预算、无主机IO/命令回放、无秘密回显、basis重复性、同锁确认后审计、失败保留与最终现场晚变。Python3.10 AST/符号/差异静态核对完成；MCP-workspace未运行lint/build/test；上述17项已随最终head两条Release各1202项通过CI。下一步按合同固定真实隔离演练的目标/采集边界与原始证据格式，再实现严格证据验证及适用范围加载；真实授权/验收到位前不启用RECOVERY_READY。工具安装、永久门禁交接、Mac薄入口及D4统一验收仍待完成，不增加新长期研究。

本批是bootstrap同一所有者内的原子审计能力与兼容新增返回字段，没有新持久schema/业务双读路径或依赖/业务迁移；PRIVATE_FILES/RECOVERY_FILES、既有回执格式、17+Manifest/250/300、九helper/三永久模板和唯一应用state保持。旧源码/证据及三组暂停研究保留，无生产、AWS、root安装或数据库操作。

## D2 VM持锁离机索引确认与耐久回执（源码已合并）

**D2_OFFHOST_CONFIRMATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3046](https://github.com/sanqin888/sanqinMVP/pull/3046)最终head `31f0bfd01bdf08491a73de9bc668e1d1d80728c6` 经[CI #7783](https://github.com/sanqin888/sanqinMVP/actions/runs/40887429269)SUCCESS（4成功/6范围跳过；两条Release各1185、Runtime1080、既有C1回归412），已合并dev `335cb5b1a117716f993b22e3dcec03edda12d1b6`，无需CI修复；无生产/AWS操作。

基于[PR #3045](https://github.com/sanqin888/sanqinMVP/pull/3045)已合并dev `b241d21e1aa4fd906ccacf2a138d1c729be6c80d` 创建 `feat/runtime-minimal-offhost-confirmation-20261029`。新增私有 `_confirm_installation_offhost_index`：原两锁/完整目标与存储预检、意图/临时门禁/原ID停写、恢复包与snapshot-review耐久保存及现场复核后，从原件重算索引并生成本轮新transfer nonce，沿原活跃FD等待准确ack。旧回执入口不自动等待第二次输入；新原生bool开关要求完整前置，不接受导入ack/磁盘成功票据或resume。

复用原有界selectors/FD flags恢复/短写/单帧接收；普通快照请求默认仍≤4096字节，只有私有索引交接使用既定≤32KiB请求。底层原64KiB接收上限不变，严格ack解析再限≤16KiB；两次等待各自最多1800秒，不代表总维护时间承诺。每阶段前后重新启动300秒现场预算，核原件/来源/原意图、门禁/停写对象、DB/存储和恢复包；FD替换、超时、EOF、错nonce/hash/字节数或漂移沿FENCE_UNCONFIRMED保留，不自动重试或开启业务。

固定新增 `installation-runs/<installationId>/snapshot-offhost.json`，schemaVersion=1、kind=sanq-minimal-snapshot-offhost-receipt，精确12字段/≤128KiB，保存准确transfer/ack ASCII原字节、原review摘要、本轮ID、完整写出/收到时间及明确的信任/false许可。纯数据复核从原review+intent/writers/恢复二件重算索引，拒绝自洽改hash替换原件；时间必须在原review收到回复之后且本次写出≤收到ack。固定root:root/0600、父0700、5GiB余量、O_EXCL/nofollow、文件/目录fsync和完整读回/metadata重核。仅本调用栈持有准确原字节时owned/退出清单允许该成员；半写、读回失败或晚变均保留。

只有活跃ack比对、VM回执实际耐久保存及最终现场复核后，才返回OFFHOST_INDEX_CONFIRMED、offHostReceiptDurable/offHostRetentionConfirmed=true与requiresOffHostRetention=false；该确认明确限定operator-ssh-peer-durable-receipt，offHostLocationIndependentlyAuthenticated=false。既有不可变索引中的offHostRetentionConfirmed仍false，表示索引生成时状态，不回写其字节。AWS来源/可信时间/restore/snapshotAvailable/recoveryReady/canExecute仍false，requiresRecoveryValidation/requiresHostRecheck仍true；客户端持久化声明不代替准确拓扑的一致性/实际恢复证据。最终两份VM核验/确认回执均晚于快照，不能要求它们出现在该快照中。

新增22项真实双帧管道、一次性文件和主机模型测试，覆盖同锁且review/恢复包后交接、客户端实际写入、FD flags、完整写出回调、数据重算/原件与自洽hash篡改、错nonce/EOF/超时模型、通道替换、保存前后原件/存储漂移、等待超过旧预算、owned原字节/严格成员、短写/同步/读回/权限/链接/大小、部分保留、禁止重放与旧入口隔离。上述22项已随最终head两条Release各1185项通过CI；完成Python3.10 AST/符号/差异静态核对，MCP-workspace未运行lint/build/test，实际Mac/SSH/恢复仍未验收。下一步为真实恢复前置证据门禁/RECOVERY_READY，再接工具安装、永久门禁交接、Mac薄入口和D4统一隔离验收；不宣称已在实际Mac/SSH/生产完成交接。

本批为私有工具事务/协议的兼容增量，生产者与读者同bootstrap同步更新，仅新增固定确认回执；不改写历史intent/marker/writers、review或恢复包，不创建第二应用state/并行业务路径。PRIVATE_FILES四材料/RECOVERY_FILES二件、17+Manifest/250/300、九helper/三永久模板、依赖/业务schema与迁移保持；三组研究继续暂停，无生产/AWS操作。

## D2 离机索引客户端耐久接收器（源码已合并）

**D2_OFFHOST_INDEX_RECEIVER_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3045](https://github.com/sanqin888/sanqinMVP/pull/3045)最终head `168699d42cbc27033e66961732e99d3993ee7c59` 经[CI #7781](https://github.com/sanqin888/sanqinMVP/actions/runs/40882535335)SUCCESS（4成功/6范围跳过；两条Release各1163、Runtime1080、既有C1回归412），已合并dev `b241d21e1aa4fd906ccacf2a138d1c729be6c80d`，无需CI修复；无生产/AWS操作。

基于[PR #3044](https://github.com/sanqin888/sanqinMVP/pull/3044)合并dev `cf99b573334eb6e1104c6ae73254748e2baf1d8f` 创建 `feat/runtime-minimal-offhost-index-receiver-20261029`。本批实现客户端索引交接的准备能力：既有索引生成器复用新增严格41字段解析器；私有transfer工厂生成独立随机32字节challenge并绑定准确索引hash/大小；客户端只在完成保存后生成确认帧。尚未把该协议接入VM原持锁等待/确认落盘链，不提升任何VM许可。

索引≤16KiB、transfer≤32KiB、ack≤16KiB，均规范JSON/严格字段/原生类型；逐项核摘要、source/安装/retention身份、账户/区域/实例/快照ARN、完整challenge名、可用区、规范UTC时间及固定材料路径，拒绝任意metadata或权限字段。客户端必须独立传入已验证SSH/本轮上下文六项：accountId、region、instanceArn、instanceName、installationId、snapshotReviewSha256；与输入不符即在IO前拒绝，不能从transfer自行建立“预期”目标。

私有 `_retain_snapshot_index_offhost` 只允许非root Linux/Darwin进程和原生true的机外操作员确认。调用者选已存在的绝对0700私有目录，逐级nofollow打开并保留/复核祖先FD身份；路径不来自VM帧，拒绝系统/生产路径、符号链接、歧义或不可信可写祖先。仅独占创建固定 `snapshot-index-<installationId>.json`、0600/单链接，短写循环、文件/目录fsync、完整读回及metadata/路径重核；不自动建目录、覆盖、删除或重试。Darwin还要求可用F_FULLFSYNC，文件/目录fsync之后执行，缺失或失败不降级；实际APFS/设备/SSH行为仍待D4。

只有全部IO和目录退出核对成功后，才返回绑定transferChallenge、installationId、review/index摘要及准确字节数的ack，clientIndexDurable/operatorConfirmedOffHost为true，canExecute/recoveryReady仍false。clientIndexDurable仅描述该进程实际系统调用/读回成功；机外位置依赖操作者及既有SSH上下文，不构成独立机器认证、AWS认证或存储硬件/真实恢复证明。索引原offHostRetentionConfirmed=false和全部false许可保持；VM尚未消费ack。断连/丢ack/部分文件均保留并阻断自动重放，未声明真正生产机外保存已完成。

新增22项纯数据、真实一次性文件与模型测试，覆盖所有必需字段/null、hash/ARN/名称/类型/权限/路径、独立上下文、实际短写与同步顺序、已有文件/链接/祖先替换、容量/读回/晚变/部分失败、Darwin能力/失败不回退、旧nonce确认拒绝、既有真实owned投影接新解析器及无VM命令/公开CLI。上述22项已随最终head两条Release各1163项通过CI；完成Python3.10 AST/符号和差异静态核对，MCP-workspace未运行lint/build/test，实际Mac/文件系统/SSH仍未验收。下一步把transfer/ack接入原持锁维护流，核准确VM回执并耐久保存确认，再落实恢复前置证据门禁和Mac薄入口/D4统一验收。

本批仅同bootstrap私有工具协议/用户侧索引文件的新增能力，旧索引41字段字节及既有VM入口行为保持，无旧数据回填、业务双读路径、依赖或业务schema/迁移；未改变PRIVATE_FILES/RECOVERY_FILES、17+Manifest/250/300、九helper/三永久模板或唯一应用state。三组研究继续暂停，无生产/AWS操作。

## D2 快照核验耐久回执与离机索引（源码已合并）

**D2_SNAPSHOT_REVIEW_RECEIPT_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3044](https://github.com/sanqin888/sanqinMVP/pull/3044)最终head `c5947522d852ba6356e2cad393f4da362a15eeab` 经[CI #7779](https://github.com/sanqin888/sanqinMVP/actions/runs/40879127073)SUCCESS（4成功/6范围跳过；两条Release各1141、Runtime1080、既有C1回归412），已合并dev `cf99b573334eb6e1104c6ae73254748e2baf1d8f`。初次CI #7778重放测试的等待线程断言遮住预期维护拒绝；同PR仅给fixture透传exchange，重放分支禁止进入等待，未改源码行为或CI门禁。

基于[PR #3043](https://github.com/sanqin888/sanqinMVP/pull/3043)已合并dev `11d733b240d1af1a27bcec5c57a8d1f034e2f1a2` 创建 `feat/runtime-minimal-snapshot-review-receipt-20261029`。新增私有 `_retain_installation_snapshot_review`，只在原两锁、完整目标/存储预检、意图/临时门禁/原ID停写、恢复包耐久保存、活跃challenge内容核验之后保存本轮回执；原内存核验入口仍不写新文件。

固定新增 `installation-runs/<installationId>/snapshot-review.json`：schemaVersion=1、kind=sanq-minimal-snapshot-review，保存完整规范请求、准确回复原始字节的ASCII字符串、完整写出/收到时间和可重算的原内容结果。原始结果继续保留写入前requiresDurableSnapshotReceipt=true；只有本流程实际O_EXCL/nofollow创建、root:root/0600、文件及目录fsync、整件读回、写后metadata稳定和最终现场复核完成，才对外返回snapshotReviewDurable=true及requiresDurableSnapshotReceipt=false。文件≤192KiB，父事务目录0700，复用5GiB余量；不增加原归档上限或改变PRIVATE_FILES四材料/RECOVERY_FILES二件。

纯数据复核先对照原intent/writers/恢复tar及回执五项准确绑定，再从恢复包原件重算目标/存储和原意图观察摘要，重跑快照内容/时间校验并逐字节比较结果；不能仅信持久化成功标记。原事务owned记录/退出清单只在持有本次准确回执字节与完整恢复包时允许该固定新成员；缺失、替换、额外文件、半写、同步/读回/保存后漂移均阻断并保留实际证据，不自动清理、重放或开启业务。

生成≤16KiB固定字段离机索引，包含准确账户/区域/源实例/快照对象、本轮challenge、意图/writers/归档/回执/目标/核验原件摘要、source/retention身份和固定材料路径；任意AWS metadata、完整回复、配置/主机原件不回显。索引只是待Mac保存的内存投影，offHostRetentionConfirmed=false、requiresOffHostRetention=true；快照先于最终回执，snapshotContainsFinalReview=false。保存回执不证明已存机外、云来源认证、可信时间或DB恢复，snapshotAvailable/recoveryReady/canExecute/restoreProven仍false。

新增20项一次性文件/主机模型及纯数据/IO测试，覆盖准确同锁/停写/耐久顺序、原件重算、字段/绑定/规范格式篡改、只投影索引、显式owned证据、实际短写/同步/读回、权限/链接/容量、失败原样保留与禁止重放、保存后存储漂移、旧入口隔离和无公开CLI。上述20项已随最终head两条Release各1141项通过CI；完成Python3.10 AST/符号/差异静态核对，MCP-workspace未运行lint/build/test，真实平台/恢复仍未验证。下一步补离机索引的耐久接收确认与真实恢复前置证据门禁，再接RECOVERY_READY/安装，D4真实恢复/中断验收仍OPEN。

本批为私有工具事务的兼容增量：生产者/读者在同一bootstrap同步发布，只新增固定回执，不改写历史意图/marker/writers/恢复包或创建业务双控制路径；无依赖、业务schema/迁移、17+Manifest/250/300、九helper/三永久模板或唯一应用state变化。三组研究保持暂停，无生产/AWS操作。

## D2 手动快照内容校验（源码已合并）

**D2_SNAPSHOT_CONTENT_VALIDATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3043](https://github.com/sanqin888/sanqinMVP/pull/3043)最终head `51a945e67d7f304a21e6f2f475284c86e708e098` 经[CI #7776](https://github.com/sanqin888/sanqinMVP/actions/runs/40870736100)SUCCESS（4成功/6范围跳过；两条Release各1121、Runtime1080、既有C1回归412），已合并dev `11d733b240d1af1a27bcec5c57a8d1f034e2f1a2`，无需CI修复；无生产/AWS操作。

基于[PR #3042](https://github.com/sanqin888/sanqinMVP/pull/3042)已合并dev `02dc3be9b3741024bc9ac31f5ad062992b0b89b9` 创建 `feat/runtime-minimal-snapshot-content-validation-20261029`。私有 `_review_installation_snapshot_content` 将已绑定目标/存储恢复包接入原同锁等待链：耐久包之后才发challenge，等待前后强制核目标原件/意图与完整现场；旧只读、恢复保存及未核验输入入口继续各自原行为。

新请求展示原账户/区域/实例、目标/存储摘要及完整 `sanq-runtime-<64位challenge>` 名称。单帧回复沿原六项绑定/64KiB/1800秒限制，内容逐项核手动快照ARN/完整名称、来源实例、available状态、区域、原生bool/int、明确空fromAttachedDisks及系统盘大小；快照可用区允许all或准确源可用区，分别保留。操作者须明确确认已认证AWS会话及完整challenge后创建，并声明准确对象/available观察时间；这些是人工声明，不构成服务端AWS认证。

完整请求写入FD后、开始读回复前记录本机UTC时间；创建/观察必须满足prepared≤完整写出≤createdAt≤available观察≤收到回复。输入选用带显式时区的RFC3339字符串、秒小数0–6位，规范到UTC微秒；拒绝无时区、未知-00:00、非法日期/偏移、超精度及epoch数值，不猜AWS数字单位。Mac薄入口尚未实现，未来须显式转换数字时间；操作者确认实际显示后创建。该顺序仅在本机/人工时钟信任范围内有效，时钟矛盾阻断，不宣称可信时间。

新增25项纯内容比较、真实管道和完整主机模型测试，覆盖all/来源区分、每个必需字段缺失/null、错账户/区域/来源/名称、pending/error/伪成功、附加盘/类型、人工声明、时区/精度/顺序、原绑定替换、原件漂移、完整短写回调、同锁且耐久包后等待、失败保留及禁止重放。上述25项已随本批两条Release各1121项通过最终CI；Python3.10 AST/符号及差异静态核对完成，MCP-workspace未执行lint/build/test，真实平台/恢复仍未验证。

通过仅返回内存 `SNAPSHOT_CONTENT_VALIDATED` 摘要和 `snapshotContentValidated/snapshotEvidenceValidated=true`，不回显任意AWS元数据或原件。awsOriginAuthenticated/trustedTimeProven/restoreProven/snapshotAvailable/recoveryReady/canExecute仍false，requiresDurableSnapshotReceipt/requiresRecoveryValidation/requiresHostRecheck为true；尚无快照核验磁盘回执或离机索引。下一步为耐久核验回执、离机定位及真实恢复前置门禁，再接安装。该私有同bootstrap输入属于内部原子增量，无新持久schema/兼容路径、依赖或业务迁移；17+Manifest/250/300、PRIVATE_FILES、九helper/三永久模板、唯一应用state及三组研究暂停保持，无生产/AWS操作。

## D2 目标存储原件与恢复包意图绑定（源码已合并）

**D2_STORAGE_RECOVERY_BINDING_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3042](https://github.com/sanqin888/sanqinMVP/pull/3042)最终head `c9c097e496573d3bbae85c57de11b3373add0f7c` 经[CI #7774](https://github.com/sanqin888/sanqinMVP/actions/runs/40859596784)SUCCESS（4成功/6范围跳过；两条Release各1096、Runtime1080、既有C1回归412），已合并dev `02dc3be9b3741024bc9ac31f5ad062992b0b89b9`，无需CI修复；未安装或执行生产/AWS操作。

基于[PR #3041](https://github.com/sanqin888/sanqinMVP/pull/3041)合并dev `db53bdaccce01cb110744fa055358c1f02f3a3de` 建立 `feat/runtime-minimal-storage-recovery-binding-20261029`。新增私有 `_retain_installation_target_storage`，在同一次原两锁/完整预检中捕获目标和存储原件，复用原意图、临时门禁、原ID停写、恢复包审计及成对耐久保存；当前不接快照等待、内容核验或安装。

恢复tar只增固定 `observations/pre-snapshot-storage.json` 成员及index.capture.snapshotStorage元数据：保存规范目标原始字节、公开SSH key原件/身份、两轮mountinfo、四次准确lsblk/只读SQL原stdout、目录/配置metadata、空表空间事实和写意图前完整观察。纯数据复核共用原验证规则重算facts，并将完整原观察摘要对照原intent.observationSha256；篡改后重算外层hash也不能替换该绑定。新owned流程强制require_target_storage=true，缺失原件不能降级为旧范围审计；旧格式与原入口保持原行为，不授予目标核验结果。

新增20项一次性文件/主机模型测试，覆盖同锁且意图前采集、冻结后/保存后复核、原件/metadata/命令/SQL/目标篡改、原观察摘要变动、缺成员/降级、字节预算、失败保留及禁止重放；旧23项测试只提取共享fixture准备方法，保留全部断言。完成Python3.10语法AST、符号/定义、差异与读回静态核对后，上述20项已随本批两条Release各1096项通过最终CI；MCP-workspace未执行lint/build/test，真实平台/恢复仍未验证。

本批按工具恢复归档的兼容增量扩展处理：读者/生产者同一bootstrap原子更新，保留历史证据格式；不是第二发布控制器或并行业务兼容路径。PRIVATE_FILES四材料、原意图/marker/writers/回执schema、现役17+Manifest/250/300、九helper/三永久模板、锁/owner/mode与原共享预算保持。单独只读facts仍保留requiresIntentBinding=true原值；新流程只在实际耐久读回及最终现场重核后返回snapshotStorageBoundToIntent/snapshotTargetStorageReviewed=true，snapshotAvailable/recoveryReady/canExecute仍false。快照内容核验、核验回执、安装/门禁交接、Mac入口及D4统一真实恢复/中断验收仍OPEN；三组研究继续暂停，无生产或AWS操作。

## D2 停写前目标与系统盘只读观察（源码已合并）

**D2_PRE_SNAPSHOT_STORAGE_OBSERVATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3041](https://github.com/sanqin888/sanqinMVP/pull/3041)最终head `cb7f490e96a00046fec26f612ceef849af03e4c7` 经[CI #7772](https://github.com/sanqin888/sanqinMVP/actions/runs/40819628612)SUCCESS（4成功/6范围跳过；两条Release各1076、Runtime1080、既有C1回归412），已合并dev `db53bdaccce01cb110744fa055358c1f02f3a3de`。初次CI #7771因测试辅助方法覆盖TestCase.run失败；同PR仅改命令模拟器命名，未修改源码行为或CI门禁，修复后最终head通过。

基于[PR #3040](https://github.com/sanqin888/sanqinMVP/pull/3040)合并dev `d7b27fe0e573a32dd637f8c03a0baeb70efc0368` 建立 `feat/runtime-minimal-pre-snapshot-storage-20261028`。在现有安装器内新增私有只读 `_observe_installed_snapshot_storage`：沿原两锁/全预检双次观察，将停写前操作者AWS实例/SSH目标材料与本机固定Ed25519公钥指纹、系统盘/固定宿主路径、PG15默认数据/WAL/表空间及配置位置绑定；只返回观察与摘要，不创建意图/门禁、不停写。

新增固定lsblk argv与原DB完整ID上的固定只读SQL，复用原300秒/单命令/输出预算；不接受调用者命令、设备路径或SQL。原始目标材料≤64KiB规范JSON且严格字段/原生类型/人工确认；源实例须唯一已附系统盘，区域/ARN/名称与既定目标一致。Linux只接受ext4/xfs根、单一普通disk/part及标准DockerRootDir；固定目录逐级nofollow并核路径/FD，拒绝分盘、同设备bind/子挂载、WAL/默认PG目录重定向、自定义/残留表空间及迁出PGDATA的主配置位置。设备名差异由明确的人工Linux系统盘绑定承载，不凭云盘名字或容量猜身份；awsOriginAuthenticated仍false。

新增23项一次性文件/主机模型测试，覆盖完整同锁只读组合、原入口隔离、严格目标/同名错ARN/错SSH key、磁盘/挂载/PG目录/表空间/配置重定向、采集中及两轮间漂移、准确命令allowlist/预算和无公开CLI。完成静态核对后，上述23项已随本批两条Release各1076项实际通过最终CI；真实主机/SSH/设备/AWS及D4恢复仍未验证，不把源码CI当生产通过。

新观察明确requiresIntentBinding/requiresHostRecheck=true；snapshotAvailable/recoveryReady/canExecute/restoreProven均false，原写意图/停写/恢复包/等待入口不调用新观察。本批按内部原子新增的只读观察能力交付，未改变持久schema、PRIVATE_FILES四材料、17+Manifest/250/300、九helper/三永久模板、唯一应用state、依赖或业务迁移；无生产/AWS操作。下一步在同一owned流程把目标/存储原始事实接入意图与恢复包审计，再接内容核验/耐久回执；D4真实设备/SSH/lsblk版本、实际完整DB恢复和中断验收仍OPEN。三组研究继续暂停、不取消。

## D2 手动快照内容核验合同（文档已合并）

**CONTENT_REVIEW_CONTRACT_MERGED_DEV / DOCUMENTATION_CI_VERIFIED / NOT_IMPLEMENTED / NOT_INSTALLED。**

本批[PR #3040](https://github.com/sanqin888/sanqinMVP/pull/3040)最终head `96396fc494fb2a7a43bc7997dbcca51af4c76051` 经[CI #7769](https://github.com/sanqin888/sanqinMVP/actions/runs/40777661283)SUCCESS（1成功/9文档范围跳过），已合并dev `d7b27fe0e573a32dd637f8c03a0baeb70efc0368`；两次提交包含完整8份文档，无源码CI修复或生产操作。

原文档批次基线为 `d6484c6d7216c32bacd9eb36a980296a25ed2152`（PR #3039），原分支为 `docs/runtime-snapshot-content-contract-20261028`；文档改动已按上述回执合并。已制定并复审[手动快照内容核验合同](Runtime手动快照内容核验合同.md)：要求停写前独立绑定SSH目标/实例，观察系统盘及完整DB/WAL/表空间覆盖，再核本轮challenge关联的新手动快照；区分字段一致与人工AWS会话核验。这些能力尚未实现，未证明生产磁盘覆盖；首版仍阻断附加盘、分离/远端存储及覆盖不明，不增加多盘编排。

本次续审对照最新安装器、24项等待测试、CI工作流/实际回执及AWS/PostgreSQL官方文档，补齐快照可用区all与区域分别比较、源/快照磁盘清单分开核验、DB仍运行时的一致恢复前置，以及拍照后回执须有离机索引的边界；同步发布手册与AWS owner入口。本批仍仅文档，未增加验证器、未改ready许可、源码、依赖、业务schema或既有17+Manifest/250/300；未执行项目测试或生产操作。下一步为停写前独立目标与设备/完整DB存储观察，再接内容核验及耐久交接；三组研究继续暂停、不取消。

## D2 快照材料有界等待与现场复核（源码已合并）

**2026-10-28 当前进度：D2_SNAPSHOT_EVIDENCE_WAIT_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3039](https://github.com/sanqin888/sanqinMVP/pull/3039) head `1a5beeb891e6e023b501f8746a602a59f5f43f96` 经[CI #7766](https://github.com/sanqin888/sanqinMVP/actions/runs/40767652506)全绿（4成功/6范围跳过；Release默认Python与3.10各1053、Runtime1080、既有C1回归412），合并dev `d6484c6d7216c32bacd9eb36a980296a25ed2152`，无需CI修复；未执行生产操作。

本批从[PR #3038](https://github.com/sanqin888/sanqinMVP/pull/3038)已合并dev `921cb579e8e4f67a04e72760f8955250ea77bfa3` 建立 `feat/runtime-minimal-snapshot-review-wait-20261028`。内部_receive_installation_snapshot_evidence只续接同一次原两锁、全预检/意图/临时门禁/原ID停写、整体范围审计与恢复包成对耐久保存；最后才进入单次输入等待。旧恢复保存/停写入口不等待，新开关与完整阶段严格关联，仍无install/snapshot-review/resume公开CLI。

输入/输出只借用调用者已打开的管道或真实terminal FD，预检拒绝普通文件、socket、同FD、反向FD及同一管道回环，记录稳定身份并在等待前后核对。不打开调用者路径、不启动命令/后台进程或新建恢复记录。selectors配合临时O_NONBLOCK有界短写/分块读，完成后恢复原FD状态标志，不关闭调用者FD；恢复标志失败也阻断。请求≤4096字节，回复≤64KiB且单行规范JSON；输出背压、零进展、EOF、超时、超量或多帧均不能变成无限等待/空成功。

等待上限固定1800秒（运维边界，不是AWS完成时长保证）。请求绑定本次installationId、intent/writers/归档/回执SHA及新随机32字节challenge；回复必须准确对应这些字段、固定kind/schemaVersion=1和非空evidence对象，拒绝重复/额外字段、非有限值、坏编码/规范化及旧challenge。该结构只说明本次输入接收，不认证evidence里的VM、磁盘、快照、时间或available状态；即使evidence自报snapshotAvailable=true也仍未验证。原始输入只在本轮内存中处理，对外仅回请求/回复/evidence摘要与字节数，不回显输入或秘密，也不落成可供resume的磁盘票据。

等待前后各重新启动300秒monotonic现场复核预算，沿同一owned调用栈重核意图/marker/目录/恢复包准确字节、来源与原Runtime/配置/备份、冻结的原三ID/DB/卷、SQL历史、plans/jobs/原锁和全部retention，再从归档复核整体范围。普通原入口仍使用原预算；不复用已过期的等待前deadline，不放宽250/300来源guard。坏通道在现场预检/安装写入前拒绝；等待阶段任何异常或晚变仍FENCE_UNCONFIRMED，保留实际门禁/停写/原件/成对恢复包，不自动开启业务、清理或重放。

本阶段结果为INSTALLATION_SNAPSHOT_EVIDENCE_RECEIVED，snapshotReview.outcome=SNAPSHOT_EVIDENCE_RECEIVED_UNVERIFIED，仅unverifiedEvidenceReceived=true、requiresSnapshotValidation=true；snapshotEvidenceValidated/snapshotAvailable/recoveryReady/canExecute仍false。它是后续快照内容核验的输入层，不是RECOVERY_READY。后续必须在当前调用栈中核准确VM/区域/存储覆盖、停写后创建顺序及手动快照available证据，再接耐久核验回执/工具安装；本批不调用AWS、不创建快照，不恢复可信时间/跨克隆研究。

新增24项真实管道/线程及完整模型测试：部分帧/实际短写、输入超时/输出背压、EOF/零进展/超量/多帧、FD类型/方向/回环/非法截止、完整绑定/challenge/严格JSON/权限字段、同锁且耐久包之后才请求、摘要不泄露与嵌套available自报不授予许可、等待超过旧300秒后新预算、错challenge/超时/EOF的保留及禁止重放、等待中plan/DB/通道变化、坏通道提前拒绝、旧入口不等待/无CLI。主机/GitHub/根身份仍为模型；完成静态核对后，上述24项已随本批两套Release各1053项通过CI。D4仍须验证真实SSH/TTY模式与帧容量、FD断连/flags、中断/重启、backup timer触发及资源/预算。

原PRIVATE_FILES四材料、intent/marker/writers/恢复包与回执格式、17+Manifest/250/300、九helper/三永久模板及唯一应用state保持，无新依赖包或业务schema/迁移。快照证据内容核验、RECOVERY_READY、逐文件安装/永久门禁、旧应用核验交接、Mac薄入口及D4统一真实隔离验收仍OPEN。三组研究暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 恢复包整体范围审计（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_PACKAGE_SCOPE_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3038](https://github.com/sanqin888/sanqinMVP/pull/3038) head `20f41f3e46deb88ec3d952dcad01125ab4b76bc2` 经[CI #7764](https://github.com/sanqin888/sanqinMVP/actions/runs/40763812539)全绿（4成功/6范围跳过；Release默认Python与3.10各1029、Runtime1080、既有C1回归412），合并dev `921cb579e8e4f67a04e72760f8955250ea77bfa3`，无需CI修复；未执行生产操作。

本批从[PR #3037](https://github.com/sanqin888/sanqinMVP/pull/3037)已合并dev `f561319216da20fb88fc9d702f8020d35aec0dc1` 建立 `feat/runtime-minimal-recovery-scope-review-20261028`。在原同锁完整停写/恢复保存流程中，生成归档与回执后、创建recovery目录前，直接从归档重建原件/host/index，核整包清单/规范USTAR/header/body/padding/尾部与原意图/writers/回执绑定。不是仅再次相信内存capture或自洽外部摘要；所有读取有原成员数、单件/总字节限制，绝不把包解压到文件系统或执行包内字节。

逐组核全部retention四材料原记录与内容派生ID，当前组绑定原意图的目标/旧Runtime source；以当前组旧封存归档重新验证17成员及原Manifest准确字节，并对照三外部备份原件及backup service。从现役配置观察提取原有纯解析主体，现场reader和包内.env/唯一state/C4共用相同规则；当前应用SHA必须与writers一致，未修改原字节或创建第二应用版本权威。

Host观察按准确argv分组，每个命令的原stdout按出现次序使用；复用现有Docker、环境/网络、有效端口/健康检查和已加载unit验证器重算，核对应摘要、原对象和全部命令消费完毕。跨不同命令不依赖JSON容器键顺序或ps展示顺序；缺少必要重复读或多余重复读阻断。实际命令客户端不参与回放，不查询已停止应用/HTTP或运行docker/systemctl；当前应用成对镜像仍经原fetch来源规则读取核对，故不称为完全离线来源认证。历史包只核记录和原字节、不执行或复活暂停研究。

审计通过只生成内存scopeReview摘要：归档/回执/capture摘要、原件/缺失项/历史组/观察数量、旧17与应用SHA、packageScopeReviewed=true。随后仍须按原规则独占耐久保存、整件读回及最终现场/历史/owned核对，才返回已保存结果；scopeReview不是磁盘安装票据。失败一律沿原FENCE_UNCONFIRMED保留停写/意图/marker/writers及已存在原件，不自动恢复或重放。旧单独停写入口不运行该审计，原恢复包/回执格式及其false许可字段保持。

| 恢复范围 | 本批整体核对 | 仍需的恢复证明 |
| --- | --- | --- |
| 旧17+原Manifest/归档 | 包内准确字节与旧封存归档一致 | 现场安装后旧应用核验 |
| 九工具/bootstrap、三drop-in原缺失 | 原固定缺失清单与index、包全集核对 | 实际安装/永久门禁交接 |
| .env/唯一state/C4及备份工具/unit | 共用原配置规则与原件对照 | SQL实际可恢复、平台来源不由此证明 |
| plans/jobs、全部已完成retention、私有目录 | 原字节/metadata/固定清单/原缺失事实及包绑定 | 全量主机恢复不由tar单独证明 |
| 四容器/镜像/挂载/网络/加载配置 | 已保存stdout数据回放与来源/既定摘要一致 | 当前现场新鲜性仍由原重核保证 |
| DB卷、uploads/sounds、SQL备份数据 | 既有现场路径/完整性摘要供核验；不复制成此工具tar | 停写后准确VM/存储覆盖的手动快照available及D4恢复 |

快照接入点明确为：本轮准确原ID停写且恢复包耐久读回/整体审计成功之后，WRITE_TOOLS之前。下一步须绑定本次installation/意图/writers/归档与准确VM、区域及存储覆盖、手动快照标识、停写后创建和available观察证据；不能把snapshotAvailable=true、裸hash或旧成功记录当确认。人工等待需单独有界，并在同一原两锁/owned调用栈中使用新的有界现场复核预算；不能复用过期命令deadline或放宽既有250/300来源guard。该等待/输入核验尚未实现，不自动调用AWS，不开放resume或提前改ready。

新增21项模型测试，覆盖完整组合与独立无主机IO审计、同锁且已冻结/保存前时序、审计失败保留、全部历史组、自洽外部hash下旧源码/原Manifest/外部备份/配置/state/C4篡改、stdout内容/加载投影不符、少/多重复读、不同命令顺序不影响语义、坏JSON、历史记录不符、缺host成员、回执/截断/尾部/成员类型/重复/超大声明、来源失败及旧入口不执行。静态检查含配置解析提取等价性、AST/名字/方法/空白、差异与准确读回；上述21项已随本批两套Release各1029项通过CI，真实系统验收仍OPEN。D4仍须验证实际内存/重复读取/300秒命令预算、真实恢复及中断边界。

completePrivateStateCaptured、snapshotAvailable、recoveryReady、readyToInstall/canExecute仍false；该表是已实现受限范围的对照，未完成整机恢复或安装交付。后续为快照核验、逐文件安装/永久门禁、旧应用核验交接、Mac薄入口及D4统一真实隔离验收。17+Manifest/250/300、九helper/三永久模板、唯一应用state、依赖包与业务schema保持。三组研究暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 私有目录清单与原缺失事实（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_PRIVATE_NAMESPACE_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3037](https://github.com/sanqin888/sanqinMVP/pull/3037) head `9114a8217588a974bd80ba92994ae7bfdfdd0393` 经[CI #7762](https://github.com/sanqin888/sanqinMVP/actions/runs/40761211135)全绿（4成功/6范围跳过；Release默认Python与3.10各1008、Runtime1080、既有C1回归412），合并dev `f561319216da20fb88fc9d702f8020d35aec0dc1`，无需CI修复；未执行生产操作。

本批从[PR #3036](https://github.com/sanqin888/sanqinMVP/pull/3036)已合并dev `39bc6a5dee82b2a638c3494d7022e68ac9f84d84` 建立 `feat/runtime-minimal-recovery-private-namespace-20261028`。恢复原件采集在原两锁内增加deploy-state完整根清单、四固定目录路径/FD身份与完整指纹、maintenance原本为空、installation-runs原本缺失或为空的事实；开始/结束采集再次核对。不把本轮随后生成的marker、事务或临时门禁当旧原件。

根清单有界至多5项，仅jobs/plans/maintenance/installations及可选installation-runs；未知/重复/缺失项直接阻断。目录均nofollow、root 0700，路径与原持有FD必须匹配；原事务目录只能缺失或严格为空，任何残件继续阻断且不清理。规范privateNamespace事实只含固定目录原identity/fingerprint、originalEntries、空maintenanceEntries及可空installationNamespace，不保存新秘密字节，不增加磁盘记录或公开CLI。index打包须验证准确字段、原owner/mode、原生整数、identity投影及准确清单，不能漏掉或扩大原缺失事实。

恢复保存续接必须携带本轮采集的原namespace事实，并在写意图前重读完整事实一致。创建事务namespace时保留真实created结果：原本缺失必须由本次调用真正创建，不能收养中途出现的空目录；原本存在则必须保持原inode。之后在本轮state_matches/owned检查中只容许自身已知的根清单变化，持续核根/四原目录/事务namespace稳定身份；原有准确意图/marker/writers/recovery目录与成员证明继续检查，未用mtime例外放过未知目录或记录。

采集/写意图前漂移不产生停写动作；已开始变更后的异常继续按原保存ID尽力围堵并FENCE_UNCONFIRMED。归档/回执期间出现未知根或维护成员、事务namespace替换，都保留实际原件与空/部分/完整恢复包，不返回成功、不恢复策略/启动业务/删除证据或自动重放。新检查仅用于本轮完整恢复保存；单独意图/停写入口保持原范围，不接纳导入的事实作为执行许可。

新增23项模型测试：准确缺失/空事实、既有空目录inode、同锁只读无write/fsync/spawn、完整归档原事实、未知根文件/目录及旧事务残件、软链接/权限、采集后未知条目/空目录出现、创建竞态拒绝收养、原空目录替换、写意图前plan漂移、首个停写动作后未知根及保存后根/maintenance/namespace晚变、严格事实解析/打包、缺原事实的续接拒绝、旧停写入口不启用新采集。既有恢复保存的晚期plan漂移测试改为首个writer动作后注入，继续断言FENCE_UNCONFIRMED及保留停写证据；新测试另证明采集后、意图前plan变化提前阻断。完成静态AST/名字/方法/空白、差异与准确读回核对后，上述23项已随本批两套Release各1008项通过CI；真实系统验收仍OPEN。真实inode/权限、SIGKILL/重启及大材料资源/300秒预算仍属D4。

本批补齐固定私有根清单及原缺失事实，completePrivateStateCaptured、recoveryReady、snapshotAvailable、readyToInstall/canExecute仍false。下一步统一对照恢复范围并接停写后准确Lightsail手动快照available核验，再进入RECOVERY_READY与工具安装；永久门禁、旧应用核验交接、Mac薄入口和D4真实隔离验收仍OPEN。17+Manifest/250/300、九helper/三永久模板、原四材料及唯一应用state权威保持，无依赖包/业务schema变化。三组研究暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 恢复包保留全部历史交付材料（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_MATERIAL_HISTORY_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3036](https://github.com/sanqin888/sanqinMVP/pull/3036) head `0ecc13c5bdc5bf8b9bdfc277417142a042ca0f6e` 经[CI #7760](https://github.com/sanqin888/sanqinMVP/actions/runs/40759140082)全绿（4成功/6范围跳过；Release默认Python与3.10各985、Runtime1080、既有C1回归412），合并dev `39bc6a5dee82b2a638c3494d7022e68ac9f84d84`，无需CI修复；未执行生产操作。

本批从[PR #3035](https://github.com/sanqin888/sanqinMVP/pull/3035)已合并dev `54209c55d6dfb2c7883f2d7f4d32b834c239a82a` 建立 `feat/runtime-minimal-recovery-material-history-20261028`。安装前原件采集从“本次retention四材料”扩展为installations目录中全部已完成retention，保留每组四份准确原字节、文件metadata、组目录及共同namespace完整指纹。固定PRIVATE_FILES四成员和各自格式保持；无历史版本选择、保留清理、恢复执行或新CLI。

扫描至多64个严格64hex目录，root 0700、四文件0600/nofollow/单链接；四成员齐全、大小预算、原目录与文件身份、规范retaining/retained记录、内容派生retentionId及两归档摘要/长度必须一致。读取前先检查本组声明大小，所有组继续受原48MiB来源总预算，打包时原件加宿主观察仍共享48MiB，原2100成员/56MiB归档/2MiB index/300秒截止保持。超预算直接阻断，不删历史、不选“最近一份”或静默漏项。未知名称、额外/不完整成员、坏记录、链接、权限或读取中替换均保留并拒绝。

历史交付包和旧Runtime归档仅按原记录核对字节/摘要，作为恢复数据保留；不执行/导入/解压其内容，也不把历史材料记录当当前安装许可、当前应用版本或历史Git来源重新证明。本次目标材料原新鲜来源审阅继续独立执行。原件清单新增retainedMaterialDirectories/retainedMaterialNamespace事实，打包固定路径集合只允许这些已审组的准确四文件，要求含本次retention；不能遗漏已声明组或任意扩展路径。

同一次原两锁、门禁前内存采集完成后，已确认停写的恢复保存阶段在生成归档前及成对保存后重新采集全部历史原字节/metadata/目录/namespace并比较。晚期增删、同字节替换或篡改均FENCE_UNCONFIRMED；保留实际原意图/marker/writers、临时门禁、已停止原容器及空/部分/完整恢复包，不启动业务、清理记录或自动重试。对外仍只返回摘要；旧单独停写入口默认不扫描额外历史。

新增25项模型测试，覆盖全部组原字节/摘要/目录、只读且数据不执行、摘要不泄露或授予许可、同锁完整保存/index/回执绑定、未知/缺失/额外成员、目录与文件软链接/硬链接/权限、坏JSON/缺字段/内容或身份不一致、组数/读取前字节预算、两轮采集间同字节文件替换、读取中同字节目录替换、停写后新增历史、回执后历史篡改的持久证据/禁止重放、打包缺组/未知路径及旧入口行为。完成静态AST/名字/方法/空白、差异和准确读回核对后，上述25项已随本批两套Release各985项通过CI；真实系统验收仍OPEN。真实系统上历史规模、内存/重复读取和300秒预算仍须D4验证。

当前只关闭了已完成retention历史材料的漏采缺口，不把completePrivateStateCaptured、recoveryReady、snapshotAvailable或readyToInstall/canExecute改为true。其余私有namespace/缺失事实的完整范围审计与停写后准确Lightsail手动快照available绑定仍OPEN；随后才可达到RECOVERY_READY并进入工具安装。永久门禁、旧应用核验交接、Mac薄入口及D4统一真实隔离验收仍OPEN。原17+Manifest/250/300、九helper/三永久模板、唯一应用state权威、依赖包与业务schema保持；三组研究暂停、不取消，未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 恢复包保留宿主原始观察（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_HOST_OBSERVATIONS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3035](https://github.com/sanqin888/sanqinMVP/pull/3035) head `138815e7ccf4b53baba9bffde26ae0156bcb9d5c` 经[CI #7758](https://github.com/sanqin888/sanqinMVP/actions/runs/40733769666)全绿（4成功/6范围跳过；Release默认Python与3.10各960、Runtime1080、既有C1回归412），合并dev `54209c55d6dfb2c7883f2d7f4d32b834c239a82a`，无需CI修复；未执行生产操作。

本批从[PR #3034](https://github.com/sanqin888/sanqinMVP/pull/3034)已合并dev `04b3e098bdeae866c3dd26ee90c43302bbda1263` 建立 `feat/runtime-minimal-recovery-host-facts-20261028`。内部恢复保存流程在原两锁、完整预检之后，写意图/marker和临时门禁之前，保存原四容器、实际镜像、Compose导出与展开配置、Docker engine/volume/network以及四unit已加载属性的固定只读命令原始stdout。复用原Docker、环境/网络绑定、有效端口/健康检查及systemd验证器，结果必须与本轮基线一致；采集失败或漂移在任何安装写入/停写前阻断。原只读观察和单独停写入口默认不额外采集。

原始输出随既有recovery.tar保存为observations/pre-install-host.json，不新增磁盘记录或CLI。该规范JSON保存命令argv/原stdout及所对应的既定基线摘要，准确绑定writers中的原四ID/镜像/策略/生命周期/config/mount与engine摘要；完整固定命令集合必须出现，拒绝任意对象、exec/stop/reload等命令及权限字段扩大。归档仅保留输出，不把argv当恢复脚本执行。Compose导出的$$和实际环境中的$分别原样保存，不在归档时再转义或解码。输出可能含数据库URL/凭据，沿用root 0700目录、0600归档/回执与完整耐久读回；对外结果只返回摘要。

原文件scope和两项内存捕获结构供既有只读源采集保留；完整保存流程改用pre-install-files-and-host-observations，第三项仅为本轮私有原始观察字节。index新增hostObservations的固定member/hash/bytes、preGate=true和completeHostStateCaptured=false；原文件capturedBytes仍只计原件，原件加观察合计受48MiB限制。观察另限128次、单次原2MiB、总8MiB，继续共享原300秒截止、2100成员/56MiB归档及2MiB index预算，不增加执行或权限通道。归档/回执原格式与未知保留规则保持；少观察原件、错摘要、字段或范围不一致均拒绝打包。

这只补齐当前受限预检使用的原始宿主观察，未证明全部Docker可选配置、全部manager属性/vendor文件来源、镜像离线恢复、DB应用凭据真实登录或完整私有历史。completeHostStateCaptured/completePrivateStateCaptured、recoveryReady、snapshotAvailable、readyToInstall/canExecute仍false，不形成第二应用版本权威，不允许覆盖工具或自动恢复业务/旧盘。后续补齐其他历史retention/私有材料范围及停写后准确Lightsail手动快照available核验，再达到RECOVERY_READY；工具安装、永久门禁、旧应用核验交接、Mac薄入口及D4真实隔离验收仍OPEN。

新增15项模型测试，覆盖私有原输出/摘要分离、同锁且门禁前采集、原意图/writers/index/回执绑定、Docker与有效加载属性漂移、只读客户端失败、独立/共享预算、缺失原件/错metadata/扩大权限、坏JSON/重复/非有限值/非规范编码、任意对象与变更命令拒绝、Compose导出与实际环境美元原字节、旧入口不采集；既有22项恢复保存测试更新采集观察点，失败保留/读回断言保留。仅执行静态AST/名字/方法/空白、差异与准确读回核对后，本批15项及更新的既有22项已随两套Release各960项通过CI；真实系统验收仍OPEN。D4须验证新增采集在真实主机上的资源/300秒预算、Compose版本差异及崩溃/重启恢复边界。

无17+Manifest/250/300、九helper/三永久模板、原四材料、依赖包或业务schema变化。三组研究继续暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 同锁恢复文件包耐久保存（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_FILE_RETENTION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3034](https://github.com/sanqin888/sanqinMVP/pull/3034) head `b8083e74be4834c07078c727c3a71f09ee498d93` 经[CI #7756](https://github.com/sanqin888/sanqinMVP/actions/runs/40728921253)全绿（4成功/6范围跳过；Release默认Python与3.10各945、Runtime1080、既有C1回归412），合并dev `04b3e098bdeae866c3dd26ee90c43302bbda1263`，无需CI修复；未执行生产操作。

本批基于[PR #3033](https://github.com/sanqin888/sanqinMVP/pull/3033)合并dev `99237607adf08bb21b1e2f6e9d68f88ce30d59b6` 建立 `feat/runtime-minimal-recovery-retention-20261028`。内部 _retain_installation_recovery 续接同一次原两锁/全部预检：写意图和临时门禁前在内存保留准确原件；本轮门禁加载、writers原件耐久保存及三原ID已知停写后，才允许保存恢复文件。新增严格阶段开关，旧观察/停写入口默认不采集或写恢复文件，无安装/恢复/resume公开CLI。

固定在本轮installation-runs/<installationId>/下独占创建recovery/（root:root 0700），先保存recovery.tar，再保存recovery.json，均root:root 0600、O_EXCL/nofollow/单链接。完整短写处理、文件与父目录fsync、整件读回及打开FD/路径身份核对；保留至少原5GiB余量。目录和文件原先存在、低容量、零写进展、同步未知或替换均阻断，保留空/部分/完整原件，不覆盖、截断、删除或自动重试。原四材料与intent/marker/writers读写白名单保持；只有当前调用栈的owned证明允许准确recovery目录/成员，namespace成功退出要求完整文件对。

归档为有界、确定性、未压缩USTAR：固定原件放在originals/<已审绝对路径去前导根后的层级>，另有准确intent/writers及recovery-index.json；运输header一律0600、uid/gid/mtime=0，原权限/owner/原缺失事实在index中保留。固定路径全集及仅plans/jobs的64hex.json扩展、文件metadata/原字节摘要、48MiB来源预算、2100成员/56MiB归档/2MiB index预算均校验；核准确成员顺序、header/body/零padding与尾部，无链接/PAX/额外成员或路径穿越。不解压到文件系统，不执行包内Python或其他字节。

index绑定准确安装ID、原意图/writers摘要及原采集摘要。回执为严格规范JSON、schemaVersion=1、独立kind=sanq-minimal-executor-recovery-receipt，准确十二字段：installationId、intentSha256、writersSha256、archiveSha256、archiveBytes、captureSha256及schemaVersion/kind、canExecute/recoveryReady/snapshotAvailable/completePrivateStateCaptured四个false；captureSha256还须对应包内index，不能仅靠自洽外部hash。只有归档已知同步/读回后才写回执，回执及成对绑定也须读回。

保存前后再核本次owned记录、冻结原四容器/DB/卷、门禁及既定来源/原Runtime/配置/备份/SQL历史；私有plans/jobs原字节、metadata、目录和原锁须匹配门禁前采集。任意晚期变化或保存未知一律FENCE_UNCONFIRMED，保留真实记录/文件及现有停写状态，不恢复原策略、启动业务或据归档恢复旧盘。SIGKILL/主机掉电及真实性能/资源边界仍由D4验证。

结果仅INSTALLATION_RECOVERY_FILES_RETAINED及摘要，recoveryArchiveDurable=true只指这份已知范围文件包；readyToInstall/hostPreflightComplete/operationSuccessProven/canExecute、recoveryReady和snapshotAvailable仍false。归档和回执明确completePrivateStateCaptured=false，不是完整RECOVERY_READY或续跑票据。完整私有状态/历史材料范围、容器与加载配置原件、停写后准确Lightsail手动快照available核验仍OPEN，不能据本批结果覆盖工具。

新增22项完整组合/真实临时文件模型测试：同锁采集/冻结/写入先后、原停写入口无额外动作、部分归档/回执、实际短写/零写/同步未知/预算/低容量、marker/私有清单/DB漂移、同字节替换、确定性原字节/权限/缺失事实、header/链接/顺序/越界/零padding/截断、严格回执绑定/坏JSON/重复或非有限值、已有对象/权限/链接/非root/旧白名单及无CLI。Docker/systemd/GitHub/根身份为模型；仅Python3.10 AST、名字/方法/空白、差异及准确写回静态核对，上述22项已随本批CI在两套Release各945项中通过；真实系统验收仍OPEN。

下一步补齐恢复材料完整范围与容器/有效加载配置，再绑定停写后准确快照available的操作者核验，完成RECOVERY_READY后才进入逐文件安装。永久门禁、原应用核验/最终交接、Mac薄入口和D4统一真实隔离验收仍OPEN；17+Manifest/250/300、九helper/三永久模板、原两锁/四材料和唯一应用state权威保持。三组研究继续暂停、不取消，无依赖包/业务schema或生产/AWS/数据库写操作。

## D2 安装前恢复原件源采集（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_ORIGINAL_SOURCES_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3033](https://github.com/sanqin888/sanqinMVP/pull/3033) head `0ddcaaeeb3bbd7b483b268d6680450b44576b9f4` 经[CI #7754](https://github.com/sanqin888/sanqinMVP/actions/runs/40719407895)全绿（4成功/6范围跳过；Release默认Python与3.10各923、Runtime1080、既有C1回归412），合并dev `99237607adf08bb21b1e2f6e9d68f88ce30d59b6`，无需CI修复；未执行生产操作。

本批基于[PR #3032](https://github.com/sanqin888/sanqinMVP/pull/3032)合并dev `178ce5b0346f2183b0dc150a5881facc06fc859b` 建立 `feat/runtime-minimal-recovery-sources-20261028`。先补RECOVERY_READY的原件采集层，未把“已有摘要”当完整恢复包，也未接收snapshotAvailable=true之类布尔输入来开放安装。新增三个内部只读函数，无公开CLI、归档写入、安装/续跑或AWS调用。

固定采集旧17+原Manifest、.env/唯一state/C4原字节、两备份unit及三外部备份文件、plans/jobs中既有64hex.json原字节，以及本次retention四份不可变材料。Runtime仍匹配旧封存归档；外部原件经原reader证明与封存源码准确相等后，使用该准确字节与外部元数据，不把单独hash当文件内容。保存九helper/独立bootstrap、三预留drop-in及两Docker完整unit原本不存在的事实。systemd原件reader拒绝任何已有drop-in，临时拒绝模板不会被当作安装前原件；采集必须发生在安装门禁写入前。

公开内部查询自行持原job→plan两锁，进入/退出核维护与未决job，刷新既定来源/工具范围，并对全组原字节、元数据、目录/清单与retention做两次稳定比较。仅返回摘要和元数据；原秘密字节仅在内部内存mapping中使用，不能直接输出/记录该mapping。原有读白名单/四材料、17及旧protected_config_snapshot固定17+5清单均未扩展，不导入九helper或目标Python。

私有plans/jobs目录固定且权限/文件单链接/nofollow严格核对；每目录最多1025项（含原锁），每文件沿MAX_FILE预算、私有内容合计16MiB、全组原件48MiB独立预算（默认与MAX_TOTAL一致）。原锁只记录元数据，不把锁当普通恢复payload复制/重建，保留原inode。任意坏权限、链接、未知成员、超限、清单/同字节换inode/晚期来源变化阻断，保留实际原件，不修复、清理或fsync。该查询不执行Docker/systemd命令、不停写或恢复业务。

仅结果INSTALLATION_RECOVERY_SOURCES_OBSERVED、scope=pre-install-original-files-only；completePrivateStateCaptured/recoveryArchiveDurable/snapshotAvailable/recoveryReady/readyToInstall/canExecute均false、requiresHostRecheck=true。尚未覆盖其余历史retention/安装事务与完整私有状态、当前完整容器/加载配置恢复材料、耐久恢复归档/读回及停写后准确Lightsail手动快照available证明。当前查询不是RECOVERY_READY，也不使已冻结事务可从文件resume。

新增18项临时真实文件模型测试：摘要无秘密/许可恒false、完整固定原字节及元数据、无写入/同步/命令、原两锁/inode、CRLF/$/$$和0400原样、私有plan按数据保存、unit原件与缺失事实、已有临时门禁拒绝、旧字节/helper冲突、同字节替换/晚期清单/来源、未知/软硬链接/坏mode/预算、原四材料及无CLI。根锚点/账户/GitHub为模型；仅Python3.10 AST、名字/方法/空白、全部原定义不变、差异及准确读回静态核对，上述18项已随本批CI在两套Release各923项中通过；真实系统验收仍OPEN。

下一步将原件采集接到同一次owned安装观察中，在写临时门禁前保留准确原件，再于已停写阶段完成私有恢复归档create-only耐久保存/读回及完整范围核对；随后绑定操作者对停写后准确Lightsail手动快照available的核验，不能自动调用AWS或据本批摘要覆盖工具。逐文件安装/永久门禁/原应用核验交接、Mac薄入口及D4统一真实隔离验收仍OPEN。三组研究继续暂停、不取消，无依赖包/业务schema或生产操作。

## D2 原保存ID受限停写（源码已合并）

**2026-10-28 当前进度：D2_SAVED_WRITER_FREEZE_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3032](https://github.com/sanqin888/sanqinMVP/pull/3032) head `986fcc8dfdb7e4d4145998efc735366ee2f099f3` 经[CI #7752](https://github.com/sanqin888/sanqinMVP/actions/runs/40711925725)全绿（4成功/6范围跳过；Release默认Python与3.10各905、Runtime1080、既有C1回归412），合并dev `178ce5b0346f2183b0dc150a5881facc06fc859b`，无需CI修复；未执行生产操作。

本批基于[PR #3031](https://github.com/sanqin888/sanqinMVP/pull/3031)合并dev `c1bbff97a3c28a867ec16ca29afa2053ba2f71cd`，分支 `feat/runtime-minimal-freeze-writers-20261028`。内部 _freeze_installation_writers 续接同一次原两锁、全部新鲜观察、新意图/marker、准确临时门禁加载及writers.json耐久保存；严格阶段开关，不从已存在记录resume，不新增CLI或完成记录格式。

首次变更前核准确owned记录/marker/目录、门禁、原四容器及宿主恢复基线。先对三原ID逐一update --restart=no，再按Web→worker→API逐个stop --time 30；DB不进入动作集合。每步前后核记录与有效门禁、项目准确四ID、Docker身份/live-restore=false/swarm inactive、DB volume摘要、原image/config/mount/startedAt/restartCount、受限HostConfig与本阶段准确策略/运行状态。只容许预期策略变化及已处理原对象退出，不推断新ID或按角色名停止容器。

阶段前后另核来源/四材料、旧Runtime与.env/唯一state/C4、宿主目录/备份实物、外部备份原件、systemd基线及DB本地只读身份/迁移历史。停写后不再要求已停止API执行Node库存或HTTP就绪；沿用停止前准确Git/镜像/库存证明并核DB历史未变。尚未扩大为完整Docker可选配置证明、真实DB应用凭据登录或停写后的恢复实物/快照available验收。

专用客户端只接受绑定原意图的准确writers字节及三角色/两动作，交给共同有界客户端时仍核准确argv；默认只读和共同客户端调用仍拒绝update/stop。单次普通命令30秒，只有此受限stop客户端45秒以容纳30秒Docker宽限；继续共享原300秒截止、两流合计2MiB、最小环境、准确原ID输出及仅结束自身CLI组。超时/输出未知不推断动作已撤销，无任意shell、名称、远端或DB变更入口。

首次变更前失败不发停写/围堵命令；变更已开始后的任意异常，只在剩余有界预算内尽力对原保存三ID禁重启并停止，随后一律FENCE_UNCONFIRMED，不因围堵看似成功改报成功。保留原意图、marker、writers及实际门禁/策略/退出状态；不恢复策略、启动业务、清理记录或重放安装。SIGKILL/主机掉电不会执行Python异常围堵，须依耐久原件和实际状态人工审阅，真实中断验收仍属D4。

仅同锁编排及最终复核成功返回INSTALLATION_WRITERS_FROZEN，内存结果writersFrozen=true；原writers.json不可变，仍canExecute=false。readyToInstall/hostPreflightComplete/operationSuccessProven/canExecute仍false，recoveryReady=false、requiresHostRecheck=true。无额外FROZEN文件或续跑票据，现有意图和原对象记录保留未知边界。

新增22项组合/真实pipe客户端模型测试：准确序列及DB/原件不变、旧入口默认不动作、首次及临近首动作前漂移、update/stop响应丢失、围堵全失败/不重放、marker/记录/门禁/额外容器/DB重启/策略/运行状态/lifetime/mount漂移、停写后DB历史/backup原件变化、完整阶段与无CLI、专用客户端精确参数/默认拒绝、45/30秒边界及坏证明/输出/预算。文件/锁/pipe为真实临时对象，Docker/systemd/GitHub/根锚点为模型；仅Python3.10 AST、全局名字/方法/空白、过程IO主体等价、差异及准确读回静态核对，上述22项已随本批CI在两套Release各905项中通过；真实系统验收仍OPEN。

下一步核此阶段CI及未知边界，接停写后手动快照available/完整旧工具恢复实物的RECOVERY_READY。逐文件工具安装、永久门禁、原应用核验/最终交接、Mac薄入口和D4统一真实隔离验收仍OPEN。17+Manifest/250/300、原四材料、九helper/三永久模板、依赖包、业务schema及唯一应用state权威保持；三组研究继续暂停、不取消，未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 原容器与重启策略耐久保存（源码已合并）

**2026-10-28 当前进度：D2_SAVED_WRITERS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3031](https://github.com/sanqin888/sanqinMVP/pull/3031) head `afb7a2132318aee338fa0fb6b5a5872f42b6bc49` 经[CI #7750](https://github.com/sanqin888/sanqinMVP/actions/runs/40709444423)全绿（4成功/6范围跳过；Release默认Python与3.10各883、Runtime1080、既有C1回归412），合并dev `c1bbff97a3c28a867ec16ca29afa2053ba2f71cd`，无需CI修复；未执行生产操作。

本批从[PR #3030](https://github.com/sanqin888/sanqinMVP/pull/3030)已合并dev `39d61bda9474b9e305bd11800f8563e323ca1313` 建立 `feat/runtime-minimal-saved-writers-20261028`，续接本轮原两锁、全套新鲜观察、独占意图/marker及临时门禁有效加载。仅内部 _save_installation_writers 开启保存阶段；原意图/门禁入口默认不写新记录，无公开CLI或旧事务resume。

在本轮私有事务目录create-only耐久保存writers.json，仍为root:root 0600、nofollow/单链接、16KiB预算、完整短写、文件/目录fsync及FD/路径身份读回。准确九字段：schemaVersion=1、独立kind=sanq-minimal-executor-saved-writers、installationId、intentSha256、applicationSha、dockerEngineSha256、containers、createdAt、canExecute=false。containers准确四角色：三原写入者与db观察锚点，保存完整64位ID、imageId、原restartPolicy、restartCount、startedAt及配置/挂载摘要；原策略不被改成no。严格拒绝重复/未知字段、错时间/JSON、短ID、重ID、API/worker镜像不一致及坏策略。

记录绑定原意图准确字节。本次owned记录证明只在耐久写入/读回成功后留在当前调用栈中；namespace和退出检查只接纳该准确原件，不从已有文件导入许可。保存后重新核来源、四材料、完整宿主稳定观察、准确marker/事务/原目录及有效门禁；记录未知、晚期漂移或残件均阻断并保留，不清理、覆盖、补写或自动重放。原PRIVATE_FILES四材料、普通namespace任意事务阻断及应用唯一state权威保持。

新增纯argv构造器只允许三保存角色的固定update --restart=no及stop --time 30，目标只能取绑定记录里的完整原ID；db/任意名称/动作拒绝。该函数不执行命令，原只读及共同有界客户端仍拒绝这两类变更，尚未接入停写执行器。结果仅INSTALLATION_WRITERS_SAVED及摘要，writersFrozen/canExecute/readyToInstall/hostPreflightComplete/operationSuccessProven仍false、requiresHostRecheck=true，不是停写完成或恢复就绪证明。

新增18项完整组合/格式模型测试，覆盖原两锁/门禁先后、四原对象与策略不变、旧入口默认不写、第二次拒绝、部分写入/同步未知、保存后主机/意图/未知成员漂移、原意图摘要绑定、严格格式/角色/ID/镜像/生命周期/策略、权限及链接、纯argv限制/既有客户端拒绝、准确owned原件证明和严格开关/无CLI。临时文件/锁为真实对象，GitHub/Docker/manager/根锚点为模型；仅Python3.10 AST、名字/方法/空白及差异/准确读回静态核对，上述18项已随本批CI在两套Release各883项中通过；真实系统验收仍OPEN。

下一步将已保存原件接到受限disable-restart→stop编排，逐次新鲜身份与门禁复核、故障只尽力处理保存ID并保持FENCE_UNCONFIRMED；真实停写仍OPEN。停写后手动快照available/完整旧工具恢复实物、逐文件安装/永久门禁/旧应用核验交接、Mac薄入口与D4统一真实隔离验收仍OPEN。无17+Manifest/250/300、九helper/三永久模板、依赖包或业务schema变化；三组研究继续暂停、不取消，未执行生产/数据库写操作。

## D2 原两锁内临时门禁加载（源码已合并）

**2026-10-28 当前进度：D2_OWNED_GATE_LOAD_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3030](https://github.com/sanqin888/sanqinMVP/pull/3030) 最终head `7787d5f5618e06a3172c6d068e57e55b228b5fbd` 经[CI #7748](https://github.com/sanqin888/sanqinMVP/actions/runs/40702042325)全绿（4成功/6范围跳过；Release默认Python与3.10各865、Runtime1080、既有C1回归412），合并dev `39d61bda9474b9e305bd11800f8563e323ca1313`。首轮两个坏marker模型暴露的底层JSON异常已统一为脱敏安装合同错误，证据保持/阻断规则不变；未执行生产操作。

基于已合并的[PR #3029](https://github.com/sanqin888/sanqinMVP/pull/3029) dev `38be9adcb89c800442badac54118a2c89b89b59e` 建立 `feat/runtime-minimal-owned-gate-load-20261028`。内部 _load_installation_deny_gates 只续接本轮完整新鲜观察和新写意图/marker，保持原job→plan两锁；无公开CLI、无旧事务resume。写门禁、reload及最终返回前核准确意图/marker原字节、唯一事务/维护全集、原目录身份和未决job；不接受导出dict或操作者布尔许可替代本轮观察。

三门禁create-only写入、耐久读回后，只允许固定 /usr/bin/systemctl --system daemon-reload。复用原有界进程IO主体，原只读Docker/systemd/runtime入口仍拒绝reload；共享300秒截止、单次30秒、两流合计2MiB及最小环境，失败只终止自身客户端组，不能推断manager动作被撤销。未知/非零/编码或输出异常保留意图、marker及全部门禁原件，无清理、重放或恢复业务。

reload后核准确文件/有效加载属性并重做来源、四材料与完整现场观察。systemd对比只扣除本轮准确三DropInPaths和两个拒绝pre命令，其他有效属性摘要须与原基线一致；旧backup unit原件完整身份、systemd根稳定身份及所有非本轮override目录仍核对。原只读systemd/未决job验证主体提取复用，默认行为保持。实际三门禁证明单独返回，不将对比投影冒充旧配置仍有效。

仅上述内部阶段全部通过时，installationIntent.startupFenceConfirmed=true、outcome=TEMPORARY_DENY_GATES_LOADED；writersFrozen、canExecute、readyToInstall、hostPreflightComplete、operationSuccessProven仍false，requiresHostRecheck=true。尚无安装CLI或完整安装/完成交接；本批不停止容器/daemon、不改restart策略、不覆盖Runtime或写DB。准确原ID停写前仍须保存恢复依据并新鲜复核，不能由加载摘要单独授权后续动作。

新增20项组合/真实pipe客户端模型测试，覆盖原两锁跨度、默认意图路径、部分写入、reload未知/不重放、marker/job/namespace晚变、未加载、Docker漂移、非本轮有效属性/override/backup原件变化、同字节门禁替换、原空目录身份、固定命令/环境及输出预算/超时/非root。文件/锁/pipe为真实临时对象，GitHub/Docker/manager/根锚点等为模型。仅Python3.10 AST、全局名字/方法/空白审阅、三段提取主体AST等价及准确写回核对，首轮CI #7747（head 92dabe00b059bf1ed281e9e19dd79a656348b8e8）执行865项，两个坏marker故障模型因底层JSONDecodeError未统一为安装合同错误而报错；已仅修正该错误边界，继续保留原件并阻断。修复后最终head已通过CI #7748，两套Release各865项；真实系统验收仍OPEN。

下一步接准确保存三原ID/镜像/策略、耐久恢复依据与受限停写；停写后手动快照available/完整旧工具恢复实物、逐文件安装/永久门禁/旧应用核验交接、Mac薄入口与D4统一真实隔离验收仍OPEN。17+Manifest/250/300、四材料、三永久模板、九helper及唯一应用state保持，无依赖包/业务schema变化；三组研究继续暂停、不取消，未执行现场或生产操作。

## D2 临时拒绝门禁原语（源码已合并）

**2026-10-28 当前进度：D2_TEMPORARY_GATE_PRIMITIVES_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

意图流程[PR #3028](https://github.com/sanqin888/sanqinMVP/pull/3028) head `11f3017e136dd40681f5aaa6b0213fa03e4c13a5` 经[CI #7743](https://github.com/sanqin888/sanqinMVP/actions/runs/40694971907)全绿（4成功/6范围跳过；Release默认Python与3.10各835、Runtime1080、既有C1回归412），合并dev `07b2275d59a2161c53adb5bdd0054c05d78b5662`，无CI修复；未执行生产操作。

本批[PR #3029](https://github.com/sanqin888/sanqinMVP/pull/3029) head `19bb93b4a56bf206fe3333cf7c28145903f8497d` 经[CI #7745](https://github.com/sanqin888/sanqinMVP/actions/runs/40699162830)全绿（4成功/6范围跳过；Release默认Python与3.10各845、Runtime1080、既有C1回归412），合并dev `38be9adcb89c800442badac54118a2c89b89b59e`，无CI修复；未执行生产操作。

本批从该dev建立feat/runtime-minimal-temporary-gates-20261028，新增三个固定临时拒绝模板与底层文件写入/有效加载属性校验原语。只占用/etc/systemd/system/<unit>.d/80-sanq-maintenance.conf：docker.service ExecStartPre=/usr/bin/false，sanq-backup.service ExecStartPre=+/usr/bin/false，docker.socket固定ConditionPathExists=!/opt/sanq/deploy-state/maintenance/active.json。不依赖尚未安装的目标Python，不导入九helper。

目录nofollow/root:root 0755，已有目录必须真实可信且为空；文件O_EXCL/nofollow/root:root 0644 create-only、完整短写处理、文件和目录fsync、准确字节/完整身份读回。仅对本次新建FD设定既定mode以兼容umask077，不修复已有对象；未知或已有成员、链接、权限不符阻断，任意失败保留已写文件/目录，不覆盖、删除或自动重试。新读原语不扩展原17成员清单或通用读取白名单。

独立加载核对先读三文件、读取原白名单固定systemctl show属性，再读文件比较。须loaded、NeedDaemonReload=no、唯一准确DropInPaths和既定vendor/backup FragmentPath；服务pre命令唯一/usr/bin/false且ignore_errors=no，socket仅触发docker.service。只返回文件/属性摘要与denyGatePropertiesObserved=true；startupFenceConfirmed/canExecute仍false。固定socket条件模板与loaded路径被核对，但本原语尚未核本次安装marker/意图和全部宿主上下文，不能单独证明围栏。

这批写原语还没有主机编排或公开CLI调用，调用方必须另行在原两锁内确认准确安装意图/marker及全部原基线；本批不执行daemon-reload、不调用stop/start/restart、不改容器策略，也未把文件写入接到意图准备入口。下一批才接明确受限的reload、原锁内准确marker绑定、有效加载复核与失败保持，全部已知成功之前不能停业务或覆盖工具。

新增10项临时目录/manager模型测试：准确三文件/加载摘要与许可恒false、umask077、本次文件不覆盖、未知成员/坏mode/目录链接、同步失败、零写进展残件、未加载/需reload/额外drop-in/错fragment、忽略失败/多命令/错socket目标、属性观察中原件变化、非root/未知unit/无CLI。真实文件与fsync，root/系统根和manager为模型；仅Python3.10 AST、全局名字/方法/空白、既有函数定义不变及准确读回，上述10项已随本批CI在两套Release各845项中通过；真实系统验收仍OPEN。

三永久drop-in合同保持，临时模板不得通过永久_installed_gate。原17+Manifest/250/300、两锁/四材料、唯一应用state保持；无新依赖包/持久化记录格式/业务schema/公开CLI变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner。准确保存ID停写、停写后快照available/恢复实物、逐文件安装/交接、Mac入口与统一真实隔离验收仍OPEN。三组研究继续暂停、不取消；未执行生产预检或安装。

## D2 原两锁内意图与marker写入（源码已合并）

**2026-10-28 当前进度：D2_INSTALL_INTENT_FLOW_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

事务目录批[PR #3027](https://github.com/sanqin888/sanqinMVP/pull/3027) head `16a4a2628695219348522bcd47cee24cf84c7d49` 经[CI #7741](https://github.com/sanqin888/sanqinMVP/actions/runs/40693801613)全绿（4成功/6范围跳过；Release默认Python与3.10各825、Runtime1080、既有C1回归412），合并dev `51d8e345f27d3bf9cbd8b0f0488b1fa772cc811d`，无CI修复；未执行生产操作。

本批从该dev建立feat/runtime-minimal-intent-flow-20261028，新增内部_record_installation_intent续接完整主机观察。必须启用全部原预检阶段且保持原job→plan两锁，不从文件导入观察dict，不以caller授权布尔值替代观察；普通只读入口默认不写记录。记录入口无公开CLI，仅源码/模型中的内部安装准备阶段，完整安装就绪及实际执行仍待后续门禁。

完整双读通过后，固定state重开FD必须与原锁目录身份一致，显式建立/核对空installation-runs根；本次ID由内部32随机字节生成，不由调用者指定。exclusive建立0700事务目录、同步及读回；自行重做原来源、现场稳定结果、四材料及维护空闲复核后，构造绑定retention/准确新旧Runtime来源与本轮观察摘要的无执行权意图，create-only耐久保存。意图已知耐久后再做同一组新鲜复核，核准确原意图/空维护，再create-only写独立kind marker；两原件摘要互绑、原目录身份和维护全集均读回，未知结果保留，不删除、重试、补造或续跑。

namespace原查询默认仍拒绝任何条目；仅本次新建的owned事务分支在退出时允许准确一个ID目录及其中唯一intent.json，并严格重读原件，其他事务/成员仍阻断。marker写入成功后不再调用要求maintenance为空的普通材料检查，而是核唯一active.json与意图互绑；同锁流程结束前再次读marker，保留原锁inode。

结果为INSTALLATION_INTENT_RECORDED及摘要，canExecute/readyToInstall/hostPreflightComplete/operationSuccessProven仍false，startupFenceConfirmed/writersFrozen=false、requiresHostRecheck=true。意图与marker落盘不证明临时拒绝门禁有效，更不证明已停写；尚不安装drop-in、不reload/停启服务、不改restart策略或工具/state/DB。源码具备这个内部写阶段不代表本次已在生产执行，也不授权从其他入口绕过未决事务。

新增10项完整组合模型测试：同锁新鲜观察后准确成对记录/许可恒false、第二次尝试保留原件、两次写持原两锁、部分意图不写marker、部分marker保留耐久意图、意图后AutoRemove漂移阻断marker、晚期维护保留、namespace同步失败保留、未知事务阻断及旧只读入口/严格前置/无CLI。临时文件/目录/锁为真实对象，外部Docker/SQL/Node/HTTP/GitHub/根身份等仍为模型；仅Python3.10 AST、静态名字/方法/空白、改动定义范围与写回检查，项目测试待CI，不把825当本批结果。

下一步核该内部写流程的CI与剩余故障边界，再接三固定临时拒绝门禁的受限安装/有效加载核对。真实解释器/Compose/DB连接、美元往返、完整耗时/限流与系统中断验收仍OPEN；准确保存ID停写、手动快照available/恢复实物、逐文件工具安装/交接、Mac薄入口仍按原D2–D4继续。无新依赖包/九helper导入/公开CLI/业务schema变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、原两锁/四材料及三永久门禁保持。三组研究继续暂停、不取消；未执行生产预检或安装。

## D2 固定安装事务namespace（源码已合并）

**2026-10-28 当前进度：D2_INSTALLATION_NAMESPACE_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

意图原语[PR #3026](https://github.com/sanqin888/sanqinMVP/pull/3026) head `261d4f2305d6d89f8e45c982baf323ea98a5cbf7` 经[CI #7739](https://github.com/sanqin888/sanqinMVP/actions/runs/40689597233)全绿（4成功/6范围跳过；Release默认Python与3.10各815、Runtime1080、既有C1回归412），合并dev `db4e29d6b55fd5905c00b46d81fcf3dded042e9f`，无CI修复；未执行生产操作。

本批从该dev建立feat/runtime-minimal-installation-namespace-20261028，新增内部固定installation-runs目录检查/创建。入口自行获取原job→plan两锁，进入前后核原未决job/维护空闲，再经固定可信锚点打开deploy-state；不接受用户路径或已导出的观察dict。默认只读查询缺失目录，严格bool create才允许在原目录父FD下mkdir 0700；创建前核5GiB加记录预算，目录与父目录fsync、读前后owner/group/mode与FD/路径身份核对。已有坏权限、链接、替换或同步未知不修复/删除。

在原锁内两次扫描事务目录，有界最多1024项；任意条目（准确hex名空目录也包括在内）都视为未决/未知而阻断，不解析成成功或自动补意图。目录缺失查询中晚出现、原目录被替换、晚期条目或维护残件都阻断并保留。只有空的固定namespace允许观察成功，结果仍canExecute/readyToInstall/operationSuccessProven=false、requiresHostRecheck=true；namespaceCreated不等于安装事务或门禁成功。

本批仅创建/核对事务根目录，不创建每次installationId目录、不写intent/marker、不开放CLI，也未将新namespace扫描接到既有所有材料/主机入口；不能声称已阻断所有其他操作。意图→marker仍须在后续固定写入编排中取得同锁新鲜主机观察并明确就绪条件，不能从本批namespace结果推导写入许可。保留原记录原语/全部既有函数定义及PRIVATE_FILES四项。

新增10项临时目录/原OS锁模型测试：缺失查询无写同步、新建与已有空目录权限/inode及许可恒false、坏mode/链接不修、任意事务残件保留、原两锁跨度/inode保持、晚期条目、目录fsync失败保留、低容量与晚期维护、目录替换、旧四材料不变/严格开关/无CLI。固定锚点/root/容量为模型；仅Python3.10 AST、静态名字/方法/空白、既有函数不变和准确读回，项目测试待CI，不把815当本批结果。

下一步继续每次事务目录与未决事务门禁的接入，再完成原两锁下新鲜预检→意图耐久→marker耐久编排及故障测试，之后接临时拒绝门禁。当前完整安装就绪、恢复实物、准确原ID停写/停写后快照available、逐文件安装/完成交接、Mac入口与统一真实隔离验收仍OPEN。无新依赖包/九helper导入/业务schema/公开CLI变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、原两锁/四材料与三永久门禁保持。三组研究继续暂停、不取消；未执行生产预检或安装。

## D2 意图记录格式与耐久原语（源码已合并）

**2026-10-28 当前进度：D2_INTENT_RECORD_PRIMITIVES_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

安装意图合同[PR #3025](https://github.com/sanqin888/sanqinMVP/pull/3025) head `810a7768e81e840e0441a133f9f8073c9496525a` 经[CI #7737](https://github.com/sanqin888/sanqinMVP/actions/runs/40687640526)成功（scope成功，其余9项范围跳过，未运行项目测试），合并dev `c3cb1f8a91de32f39be4159306f364793b72176d`。

本批从该dev建立feat/runtime-minimal-intent-records-20261028，实现合同的格式与底层耐久写入原语。意图准确九字段、marker准确四字段，均为sanq-minimal-executor-install-intent独立kind/严格整数schemaVersion=1、准确installationId/摘要/来源SHA，意图canExecute严格false，createdAt为有界精度UTC Z时间。拒绝未知/重复字段、非有限JSON、bool冒充整数、非规范原字节和超16KiB记录；marker摘要必须绑定原意图规范字节。

新增仅内部使用的FD读写原语，只允许intent.json/active.json，不扩PRIVATE_FILES或原四材料格式。写要求root及已核0700私有目录FD，O_EXCL/nofollow/0600 create-only；完整处理短写，文件fsync、目录fsync、准确读回并保持打开FD核原路径身份/元数据，失败只关闭FD，保留空/部分/完整残件，不unlink、截断、重放或清marker。读要求普通单链接0600、大小/FD与路径完整身份稳定和严格字节格式。

这只是记录原语：不创建installation-runs namespace，不核原两锁或新鲜主机事实，不保证marker之前已有耐久intent，也不把调用者数据当安装权限。当前没有任何公开CLI/主机编排调用这些写原语。后续必须用固定路径编排在原两锁内自行取得新鲜观察、完成意图耐久后才允许marker写入；不能直接将此底层函数当安装入口。整体hostPreflightComplete/readyToInstall/canExecute等原许可保持false，不写应用state或受保护工具。

新增12项临时目录/FD模型测试：规范格式与相互绑定、字段/类型/身份/摘要/UTC边界、重复/非规范/超限/非有限JSON、错意图摘要、create-only/模式/inode、短写与零进展、部分写异常、文件或目录fsync失败、读回失败/晚期权限变化、软硬链接/FIFO/坏权限、非root/坏目录/任意名称拒绝及无新CLI/四材料不变。真实临时文件和fsync，root身份/属主为模型；未运行项目测试，仅Python3.10 AST、静态名字/方法钩子/空白、原所有函数定义不变和写回核对，项目结果待CI。

下一批接固定installation-runs目录、未决事务扫描与原两锁下的意图→marker耐久编排，补目录创建/锁竞争/新鲜来源晚变及半记录保持；之后接临时拒绝门禁。该后续编排与主机执行就绪仍OPEN，不能据本批写原语成功宣称安装围栏已生效。无新依赖包/九helper导入/公开CLI/业务schema变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、原两锁/四材料和三永久门禁保持。三组研究继续暂停、不取消；未执行生产预检、安装、备份或数据库操作。

## D2 安装意图记录合同（已合并）

**2026-10-28 当前进度：D2_INSTALL_INTENT_CONTRACT_MERGED_DEV / DOCUMENTATION_ONLY / NOT_INSTALLED。**

2026-10-28 续接：PR #3024已合并；补齐中断时未同步的运行手册并核对六份文档。首次安装不假定guard或socket条件已部署/加载，marker存在本身不证明已阻断启动；只有临时拒绝门禁确认有效加载后才能进入停写。该合同批已通过PR #3025合并dev。

预检C组合批[PR #3024](https://github.com/sanqin888/sanqinMVP/pull/3024) head `cb1e1c38d972ed61d255333cc6191d7fb6f9ed88` 经[CI #7735](https://github.com/sanqin888/sanqinMVP/actions/runs/40595181934)全绿（4成功/6范围跳过；Release默认Python与3.10各803、Runtime1080、既有C1回归412），合并dev `8722324be77795ea5f9d0acbc4935b99cf68c0cd`，无CI修复。原批LOCAL/未运行描述仅为当时审阅状态；未执行现场预检或安装。

本批基于该dev建立docs/runtime-minimal-install-intent-contract-20261027，完成下一阶段安装意图记录合同。A/B/组合C的模型与CI证据已齐，但现场解释器/Node/Compose/DB连接、真实美元往返、完整运行耗时/限流、恢复实物与D4系统中断验证仍OPEN；hostPreflightComplete/readyToInstall不翻转。可继续实现安装执行器源码及故障模型，不等于允许生产写入。

选择独立/opt/sanq/deploy-state/installation-runs/<installationId>/保存安装事务记录，不扩展installations/<retentionId>/原四份不可变材料。意图先以create-only耐久保存并读回，再以独立kind的maintenance/active.json绑定准确意图摘要；临时拒绝门禁有效加载前不停止业务、不改策略、不覆盖工具。完整字段、顺序和中断规则见交付合同新节。

本批只更新六份文档，无代码/测试/依赖/CLI/持久化实现变化；新namespace/意图格式均为待实现合同。下一批实现意图与marker的严格格式、受限耐久写入及每个中断边界的模型，随后接临时拒绝门禁。调用者不能用导出的观察dict或布尔值授权写入，既有假值不被改成真值来绕过就绪。恢复实物、准确保存ID停写、停写后手动快照available、逐文件安装/完成交接、Mac薄入口及统一真实隔离验收仍OPEN。

无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner或项目测试；固定17+Manifest/250/300、九helper、原私有四文件/两锁及三永久门禁保持，三组研究继续暂停、不取消。仅作源码/合同审阅，未执行生产操作。

### 安装意图记录合同（2026-10-27，待实现）

本节将既有RECORD_INSTALL_INTENT细化，不新增发布控制器或恢复研究。安装仅处理工具，唯一应用current/previous仍来自原.sanq-release-state.json。

| 对象 | 固定格式与用途 |
| --- | --- |
| 独立根 | /opt/sanq/deploy-state/installation-runs，root:root 0700真实目录；仅在固定可信父目录下不存在时创建，已有坏权限/链接拒绝，不修复。现有installations材料目录与PRIVATE_FILES四项保持 |
| 本次目录 | installation-runs/<installationId>/，installationId为本次独立生成的64位小写hex身份，root:root 0700，拒绝覆盖/复用已有同名目录；不以应用SHA或retentionId作为可重跑身份 |
| intent.json | root:root 0600普通单链接、UTF-8规范JSON加单LF、≤16KiB，create-only；准确九字段见下文。只记录意图与观察摘要，不保存秘密、不充当执行许可 |
| maintenance/active.json | root:root 0600普通单链接、create-only；准确四字段schemaVersion、kind、installationId、intentSha256。kind为sanq-minimal-executor-install-intent，schemaVersion严格整数1，两个摘要/身份为64位小写hex；不是sanq-maintenance-marker v1–v6 |
| 阶段/恢复记录 | 后续按原安装阶段增加独立记录和实际恢复原件，不改intent.json，不把阶段事实塞回不可变四材料；本节不提供自动resume/replay或“当前应用”索引 |

intent.json准确字段：schemaVersion（严格整数1）、kind（sanq-minimal-executor-install-intent）、installationId、retentionId、targetSourceSha、installedRuntimeSourceSha、observationSha256、createdAt、canExecute（严格false）。两个source为准确40位小写Git SHA；installedRuntimeSourceSha是已核旧Runtime归档来源，不是应用current的替代值；retentionId/observationSha256为64位hex。createdAt使用严格UTC时间格式，仅审计时间，不证明可信时间。禁止未知/重复字段、bool冒充整数、非规范字节及缺失值；intentSha256绑定规范intent原字节。

观察摘要绑定同一锁内完整观察的稳定结果，包括原配置/唯一state原件摘要、当前保存容器/image/策略/挂载、有效unit及外部原件、部署材料/来源等。不得从用户可写文件导入观察dict，或接受caller-supplied preflightPassed/authorized=true。未来写入口应自行在原两锁内完成新鲜核验，且写入前重核材料、未决job、维护为空及目录身份；公开观察输出保持无执行权。

| 顺序 | 耐久要求 | 中断/未知结果 |
| --- | --- | --- |
| 1. 核验和持锁 | 原job锁→plan锁顺序；核新namespace内是否有未决/未知事务，固定目录/容量预算，重核现场与材料 | 任一失败只阻断；不清旧记录，不从旧观察恢复资格 |
| 2. 创建本次目录 | 只创建新0700目录，同步目录及父目录、核读回身份 | 空/半目录也作为本次残件保留；不自动删后重试 |
| 3. 写intent.json | O_EXCL/nofollow，完整写、fsync文件/目录、准确读回及原路径身份核对 | 写/同步/读回未知保留实际字节；不得补造成功或继续写marker |
| 4. 写安装marker | intent已知耐久后，重新核maintenance为空，准确create-only写四字段marker，同步文件/目录并读回身份 | 空文件/部分JSON/未知marker仍保留；若源码guard被调用应拒绝非空维护目录，但首次安装不假定它已部署/加载，不从marker存在宣称已阻断启动、已停写或临时门禁已加载 |
| 5. 进入LOAD_DENY_GATES | 仅marker与意图准确互绑且原两锁仍持有时，才安装三固定临时拒绝文件并核有效加载 | 门禁未知时不能改restart策略、停止原容器或覆盖Runtime；不清marker来重开 |

只有intent目录/文件存在、marker尚不存在时，意图不是维护围栏：旧业务/启动路径尚未被本事务冻结，也未被本事务修改。新installer必须因未决事务阻断新安装并重新审阅，不能自动补marker或继续；本节不让日常发布从installation-runs读取第二份应用权威。未来installer读取新namespace是新增实现要求，目前_idle_for_materials尚未扫描它，不能仅建目录就声称已封堵并发。

源码中的startup guard对非空maintenance目录拒绝，普通应用guard不能接受安装kind；socket仅在包含固定ConditionPathExists的unit配置已有效加载时按active.json存在性阻断。首次安装不假定这些辅助件或unit配置已经部署/加载，因此必须先确认独立/usr/bin/false临时门禁及socket条件有效，不能把marker刚落盘当作启动围栏。保留三固定路径，不新增sudoers、timer或常驻service。完成安装后仍按原合同最后清准确本次marker，未知结果人工审阅，不自动恢复/重放。

后续首个实现批次须覆盖格式/大小/权限/链接/命名、原锁竞争、新鲜观察与来源晚变、每次create/write/fsync/readback失败、半意图/半marker及已有残件保留，并验证旧四材料未被改写、无容器/系统操作发生；再接临时拒绝门禁。真实写入口开放、隔离验收和生产执行仍分别受原门禁控制，本合同不授权本次执行。


## D2 预检C组合回归（源码已合并）

**2026-10-27 当前进度：D2_COMBINED_PREFLIGHT_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

预检B[PR #3023](https://github.com/sanqin888/sanqinMVP/pull/3023) head `802e6610927b042917ebf80f96afd625a2a2c403` 经[CI #7733](https://github.com/sanqin888/sanqinMVP/actions/runs/40592294258)全绿（4成功/6范围跳过；Release默认Python与3.10各795、Runtime1080、既有C1回归412），合并dev `741448bc9c039ed553c67e5b7e68d793a83b5f9e`，无CI修复；未执行现场预检或安装。

本批从该dev建立test/runtime-minimal-combined-preflight-20261027，开始C组合回归与合同收口。新增8项组合测试，沿已有D1材料/root文件模型建立完整原件、配置、Docker/systemd/文件/资源、环境网络、迁移库存/Git/历史、有效端口health和外部备份观察。临时文件/目录/锁为真实对象；外部Docker/manager/SQL/Node/HTTP/GitHub/账户和锚点为模型。迁移阶段本身不再整体替换，接固定库存命令的模型结果与Git原始blob模型并执行实际Python校验。

覆盖全阶段成功仍无安装许可/无写同步、实际命令接线持原两锁、全局两遍共4次库存模型读取、外部同字节替换、AutoRemove晚变、迁移中历史改变、晚期维护marker保留、最终来源复核失败及严格开关。只审阅Python3.10 AST/静态名字/重复方法与写回，不运行项目测试。新增测试尚待CI，不把795计成本批结果。本批无生产Python/命令/格式/许可变化；A/B源码虽已合并，C尚未通过自身CI，不宣称闭环已完成。

预检责任核对：17/Manifest与材料来源、原配置和唯一发布state、容器/挂载/网络/环境、systemd有效配置、备份gzip与资源、固定HTTP就绪、迁移Git/历史及外部备份原件均已有只读源码路径和分项模型；本批补组合关系。applicationConfigurationObserved/hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute等仍false。databaseLoginVerified=false表示未独立以应用凭据登录，fullApplicationConfigurationProven=false表示未证明全部可选配置；不能只凭局部字段或模型成功消除这些边界。现场系统组合、真实Compose美元往返、DB连接行为、运行时权限及恢复材料均待统一隔离验收，仍不允许现场写入。

性能/范围核对：源码结构每次完整观察含两轮迁移阶段、每阶段内部两遍，因此库存命令共4次，Git原件也随各遍重读；实际HTTP请求总量取决于库存条目与原D1来源请求，未测得完整生产墙钟/限流结果。命令共享300s预算不等于整个网络/文件预检有硬300s上限。不虚报性能验证，也不为此恢复暂停的来源/可信时间研究；如后续优化，仅考虑本次观察内不可变准确对象，不缓存最新CI/主机成功资格。

下一步先由CI验证这批组合测试并根据日志修正，再据最终源码完成C的未证明项清单和安装意图记录合同；不得直接把本批模型当readyToInstall。新安装kind/journal、临时拒绝门禁、停写/手动快照available/完整恢复实物、逐文件安装/交接、Mac薄入口和D4统一真实隔离验收仍OPEN。无新依赖包/九helper导入/持久化格式/CLI/业务schema变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、私有四文件和三永久门禁保持。三组研究继续暂停、不取消。

## D2 预检B外部备份实物绑定（源码已合并）

**2026-10-27 当前进度：D2_EXTERNAL_BACKUP_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

预检A[PR #3022](https://github.com/sanqin888/sanqinMVP/pull/3022) head `d7166403fd668b0183fb2b83d3399f8660c2ebe2` 经[CI #7731](https://github.com/sanqin888/sanqinMVP/actions/runs/40591551676)全绿（4成功/6范围跳过；Release默认Python与3.10各787、Runtime1080、既有C1回归412），合并dev `2a4f70b62ca7441b137e9adab953e2cc70a69b88`，无CI修复。原批LOCAL/未运行说明为当时状态；仍未执行生产预检或安装。

本批从该dev建立feat/runtime-minimal-external-backup-20261027，实现审计B。固定读取/home/ubuntu/backup-db.sh、/usr/local/sbin/sanq-backup-protected-nginx及/etc/sudoers.d/sanq-backup，原字节分别绑定本轮已核旧封存Runtime的ops/backup对应成员，不扩大原17清单。逐层目录FD nofollow，普通root父目录及ubuntu用户目录按各自owner/group、无组/其他写和特殊权限核对，进入/退出核路径与FD稳定身份；不把ubuntu主脚本改成root所有。

文件nofollow/非阻塞打开，必须普通单链接、非空且≤原MAX_FILE，主脚本ubuntu:ubuntu 0750、helper root:root 0755、sudoers root:root 0440，沿既有安装合同检查而非修改。完整有界读取后核FD/原路径的dev/inode/大小/mtime/ctime/owner/gid/mode/link一致，再逐字比较封存源；相同字节换inode也拒绝。只返回固定路径、源成员、SHA256/大小/身份与目录身份，不输出脚本正文。

新增严格bool include_external_backup，要求全部前置直到effective_configuration；内部_observe_installed_external_backup在原两锁/全局双读中核三文件，旧接口不触发。仅externalBackupExecutablesObserved=true及摘要，backupExecutionVerified/restoreProven=false，整体hostPreflightComplete/applicationConfigurationObserved/readyToInstall/canExecute等继续false。未执行脚本、sudo、rclone、备份或恢复，不自动修权限/装文件/清残件；有界文件读取不扩称独立硬时间上限或现场备份成功。

新增8项临时真实文件模型测试：三原件准确摘要/无执行写入、逐文件权限与字节、不存在/软硬链接/FIFO、父目录写权限/链接、账户身份、读取中同字节替换、空/大小预算及前置开关/无CLI。root锚点与账户为模型，未运行项目测试；仅Python3.10 AST、全局名字/方法/空白审阅和准确写回核对，不把787当本批通过。完整阶段组合与真实系统验证留C/D4。

A已合并、B源码已通过PR #3023合并dev；下一步C做组合故障回归、逐项核预检合同并明确未证明项，不直接翻转整体完成许可。之后按既定顺序进入安装意图/临时拒绝门禁及恢复实物/停写快照、逐文件安装/交接、Mac入口和统一真实隔离验收。无新依赖包/九helper导入/持久化格式/公开CLI或业务schema变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、私有四文件及三永久门禁保持。三组研究继续暂停、不取消；未执行生产操作。

## D2 预检A有效容器配置（源码已合并）

**2026-10-27 当前进度：D2_EFFECTIVE_CONFIGURATION_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

审计文档[PR #3021](https://github.com/sanqin888/sanqinMVP/pull/3021) head `8d6ea058fcfc525b832845de105c7aec645a462c` 经[CI #7729](https://github.com/sanqin888/sanqinMVP/actions/runs/40590497085)成功（仅scope成功，其余9项范围跳过，未运行项目测试），合并dev `1fa95bbc7253a3a7ca0278207b410e97e13b8898`。

本批从该dev建立feat/runtime-minimal-effective-configuration-20261027，实现审计A的端口/healthcheck/AutoRemove只读核对。固定角色只允许127.0.0.1上的同号TCP端口：API4000/5555、worker4001、web3000、DB5432；Compose ports、HostConfig.PortBindings与NetworkSettings.Ports的实际发布项逐项一致，拒绝缺多/重复/公开地址/UDP或错端口。镜像暴露但未发布的Ports=null不当成对外端口，不生成端口修复。

保存完整容器ID/image/config摘要重新核对，AutoRemove/PublishAllPorts/Privileged须严格false。healthcheck从已观察image默认值合并Compose准确覆盖，核Test/Interval/Timeout/Retries/StartPeriod/StartInterval及类型；禁止disable/NONE/未知字段，显式时长只接受整数ns/us/ms/s/m/h，非支持格式阻断不猜测。Compose导出test中的美元按原规则只解码一次，实际/image默认不改；不执行healthcheck命令或改容器。

新严格bool include_effective_configuration要求此前直到migrations全部启用，内部_observe_installed_effective_configuration在原两锁/同截止/全局双读内调用新阶段；旧入口默认不调用。结果仅effectiveContainerConfigurationObserved=true与各角色端口/health摘要及保存ID，applicationConfigurationObserved/hostPreflightComplete/readyToInstall/canExecute等整体许可继续false。当前明确依赖的HostConfig检查为原restart策略、实际挂载/网络与解析覆盖、Privileged，加本批AutoRemove/PublishAllPorts/PortBindings；并不声称已比较所有Docker可选HostConfig字段或证明全应用配置。

新增8项离线Docker模型测试：合法摘要/输入不变、自动删除/自动发布/提权、缺多/公开/不一致实际端口、Compose端口/协议/重复、health命令/时长/整数类型/disable漂移、美元一次解码与未发布端口、保存config与时长格式、旧入口/前置开关/无CLI。仅Python3.10 AST、全局名字/方法/空白审阅及准确读回，项目测试待CI。组合全阶段故障与真实Compose导出差异留C/D4，不将模型等同真实Docker验收。

A源码已通过PR #3022合并dev；下一批B补外部备份脚本/helper/sudoers绑定，之后C统一组合及预检合同收口。安装意图、临时拒绝门禁、完整恢复实物与准确停写/快照、逐文件安装/交接、Mac入口和统一真实隔离验收仍OPEN。无新依赖包/九helper导入/持久化格式/公开CLI或业务schema变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；固定17+Manifest/250/300、私有四文件及三永久门禁保持，三组研究继续暂停、不取消。未执行现场预检或生产安装。

## D2 剩余预检缺口审计（已合并）

**2026-10-27 当前进度：D2_PREFLIGHT_GAP_AUDIT_MERGED_DEV / DOCUMENTATION_ONLY / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

原两锁迁移接线批[PR #3020](https://github.com/sanqin888/sanqinMVP/pull/3020) head `e4d1dd8dc333832d605dc757d2db60de99d8b831` 经[CI #7727](https://github.com/sanqin888/sanqinMVP/actions/runs/40589684080)全绿（4成功/6范围跳过；Release默认Python与3.10各779项、Runtime1080、既有C1回归412），合并dev `6a1e423bcf4b0c1f74c6937d5a60cb6638ed0653`；无CI修复，未执行现场预检或安装。

本批基于该dev，在docs/runtime-minimal-preflight-gap-audit-20261027完成剩余预检源码审计。结论：现有来源/17原件/私有材料/环境/挂载/网络/资源/备份gzip/systemd/迁移观察已接线，但完整有效应用配置和外部备份执行文件绑定仍未齐全，不能将hostPreflightComplete、applicationConfigurationObserved或readyToInstall改为true。审计仅静态事实，无生产故障判断。

后续只读预检收敛为三批：A补端口/healthcheck/AutoRemove及保存身份漂移；B补固定外部备份脚本/helper/sudoers原件与旧封存源码绑定；C统一组合回归并逐条核对预检合同，明确真实隔离验收边界，再进入既定安装意图/临时拒绝门禁。完整表及退出条件见交付合同本节。不能仅因本地测试条目增加或多个观察flag为true而宣布预检完成。

本批只更新六份文档；无代码/测试/依赖/业务schema/持久化格式/CLI变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner或项目测试。三组研究继续暂停、不取消；固定17+Manifest/250/300、九helper、私有四文件和三永久门禁不变。所有安装写入、准确原ID停写、手动快照available/恢复实物、Mac入口、统一真实隔离验收与生产交付仍OPEN。

### 剩余预检审计：范围、批次与退出条件

核对依据：install_minimal_executor.py的_docker_snapshot、_application_binding_snapshot、_systemd_disk_snapshot与_observe_installed_migrations；ops/backup/sanq-backup.service、backup-db.sh、sanq-backup.sudoers，以及C4路径合同runbook。此处路径来自源码/历史安装合同，未声称已观察当前VM。

| 批次 | 已有证据与实际缺口 | 有限实现范围 | 退出条件 |
| --- | --- | --- | --- |
| A：有效容器配置 | 已核image/命令/Env/挂载/网络、Running/healthy/Privileged=false；未把端口与healthcheck绑定到已核Compose/镜像，未拒绝AutoRemove | 将固定角色端口的HostConfig.PortBindings及NetworkSettings.Ports、Config.Healthcheck、AutoRemove纳入只读核对和稳定摘要；同时列清该安装流程实际依赖的其他HostConfig字段，拒绝未经合同支持的偏差，不泛化成全Docker配置框架 | 错端口/公开绑定、伪healthcheck、AutoRemove=true、实际端点或保存身份中途变化均阻断；合法原配置通过；两锁/无写/无新CLI回归通过实际CI |
| B：外部备份执行实物 | 已核备份unit字节/加载属性，ExecStart=/home/ubuntu/backup-db.sh；仅核Runtime内模板不证明这个外部可执行原件相同 | 对/home/ubuntu/backup-db.sh、/usr/local/sbin/sanq-backup-protected-nginx、/etc/sudoers.d/sanq-backup做固定路径nofollow/普通单链接/有界读取与前后身份核对，逐字绑定旧封存17中的对应成员；按既有安装合同核owner/mode，主脚本仍ubuntu执行，root helper/sudoers仍窄权限 | 缺失、链接、坏权限、任一字节/原路径inode变化阻断且保留原件；不执行备份、sudo或rclone，不修权限、不装文件，不将三外部对象加入17；原模型及新增回归实际CI通过 |
| C：预检合同收口 | 当前多个局部观察成功仍缺整体资格；databaseLoginVerified/fullApplicationConfigurationProven等false不是可被静默忽略的完成证据 | 逐条对照REVIEW_INPUTS和后续阶段的责任；将A/B接入同一锁/截止/双读，添加有代表性的整体故障组合；明确DB目标/读取历史与实际登录验证的差别，必要检查以固定只读方式实现或写明仍阻断 | 所有必需项均有准确实现与失败测试；未证明项明确保持阻断，不能靠聚合flag或替身宣布通过；形成下一阶段可审阅的安装意图记录合同，真实隔离测试留D4且不得标已验收 |

A的端口/healthcheck比较须采用已有Compose导出语义：美元只在对应导出值上按准确规则比较，不能改写原文件/创建配置或再次全局转义。B的/home/ubuntu脚本位于用户目录，按既有运行身份与前后路径身份核验，不擅自改为root所有；root helper/sudoers的父目录须保护。实际元数据不符只能阻断并审阅，历史runbook中的安装命令不能重跑。

C还须量化一次完整观察的Git请求数、字节量与命令时间预算。当前迁移阶段内部两次、整体再两次会重复读取Git对象，是否触发速率/时限尚未实测，属于交付可用性待验，不是已经发生的生产问题。若需优化，只考虑本次受锁观察内准确不可变对象的复用；最新CI/发布状态与主机观察仍须新鲜，禁止跨调用“通过”缓存或新建版本权威。

快照与恢复责任保持既定顺序：安装前先确认恢复材料的可获得性及保存方案，完整旧原件需在覆盖前耐久保存；手动快照的available确认属于保存原ID停写并抑制重启之后的RECOVERY_READY，不要求在仍营业时提前拍一份来满足只读预检。恢复实物、临时拒绝门禁、安装kind/journal、逐项安装与完成交接仍是D2后续实现，不能用预检报告代替。

本审计不要求实现OS供应链/系统Python来源、自建CPython完整依赖证明、离机CAS/CA/CRL/enrollment/可信时间/跨克隆防护；这些继续暂停。也不新增timer、常驻服务、云凭据、常规helper或第二发布入口。下一批从A开始，A/B/C收口后沿现有D2安装阶段继续，不另起一轮无限预检设计。


## D2 迁移观察接入原两锁（源码已合并）

**2026-10-27 当前进度：D2_LOCKED_MIGRATIONS_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

库存/历史双读批[PR #3019](https://github.com/sanqin888/sanqinMVP/pull/3019) head `05ff70bd564a16004e9e78754a6e5d6d6a1b0919` 经[CI #7725](https://github.com/sanqin888/sanqinMVP/actions/runs/40589019392)全绿（4成功/6范围跳过；Release默认Python与3.10各771、Runtime1080、既有C1回归412），合并dev `cb42cd20cd3f16a061372456df246e9438573e02`，无CI修复；未执行生产预检或安装。旧批LOCAL/未运行描述仅为当时审阅状态。

本批从该dev建立feat/runtime-minimal-locked-migrations-20261027。将已实现的迁移库存/历史/Git来源双读接入原_observe_installed_runtime：新增严格bool include_migrations，必须启用全部既有阶段直到application_binding；新内部_observe_installed_migrations只打开这些开关。当前SHA取自本轮原配置观察，保存容器与镜像pair取自本轮Docker，DB身份/历史摘要取自本轮prerequisites，命令沿同一monotonic deadline与原最小环境。两次全局观察均在原job/plan两锁内执行该阶段，比较完整稳定结果，并保留前后材料/来源/原文件与维护空闲复核。

仅迁移分支成功时返回databaseMigrationParityProven/applicationReleaseAuthenticated=true与摘要，不改旧接口默认行为；整体hostPreflightComplete/installedBaselineObserved/applicationConfigurationObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven继续false、requiresHostRecheck=true。迁移阶段自身双读与全局双读共同覆盖来源/库存/历史中途变化，不产生持久化批准或新应用版本权威；失败直接保留实际证据，不写marker或恢复业务。完整主机预检仍部分完成，不能据此安装。

新增8项组合模型测试：两次接线/权限恒false、原两锁跨度、全局迁移摘要漂移、晚期维护marker保留、来源失败传播、旧接口不触发新阶段、前置开关/严格bool和无公开CLI。依赖已合并的独立采集模型，组合测试中的迁移阶段为替身，不能当真实Docker/DB/Node/PID1验收。仅Python3.10 AST、全局名字/方法钩子、差异及读回检查；项目测试待CI，不把771当本批通过。

下一步按合同审计剩余有效配置/主机预检缺口，收口后进入安装意图与临时拒绝门禁；恢复实物/准确原ID停写/快照available、逐文件安装与交接、D3 Mac薄入口和D4统一真实隔离验收仍OPEN。无新依赖包/九helper导入/CLI/持久化格式变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner。仅原观察主体接线加一内部包装，采集/来源/命令等全部其他已有函数保持；固定17+Manifest/250/300、私有四文件/三永久门禁不变。三组研究继续暂停、不取消；无业务schema/迁移或生产操作。

## D2 当前迁移库存与历史双读（源码已合并）

**2026-10-27 当前进度：D2_MIGRATION_SNAPSHOT_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

Git对象批[PR #3018](https://github.com/sanqin888/sanqinMVP/pull/3018) head `9a18df2983674e03e714ae8f66482e09cfea5536` 经[CI #7723](https://github.com/sanqin888/sanqinMVP/actions/runs/40587929409)全绿，合并dev `eb17c43f29ceff3622cff50451b1137433916f65`；无CI修复，未安装。原批LOCAL/未运行描述保留为当时审阅状态。

本批分支feat/runtime-minimal-migration-snapshot-20261027。新增固定保存API完整ID的docker exec读取命令，用/usr/bin/env -i清空NODE_OPTIONS/NODE_PATH等环境、固定PATH与/usr/local/bin/node --eval，只调用fs/crypto读取/app/apps/api/prisma/migrations普通SQL原字节，沿原collector的10000项/单项2MiB/合计64MiB预算。固定脚本无Prisma/npx/依赖安装或应用模块加载，不创建新容器；只扩运行前置白名单的准确形态，原Docker通用白名单仍拒绝exec。

内部_installation_migration_snapshot重复两次：准确当前SHA的最新main CI/成对发布证明须匹配传入的已保存镜像pair；读取保存API ID的完整库存、保存DB ID的原固定只读SQL，DB身份和完整历史摘要必须与前置观察一致，再调用Git对象/全量已应用判定。两次库存/历史/Git摘要或发布证明变化阻断，只输出摘要/来源/容器身份，不返回SQL或历史正文。局部结果databaseMigrationParityProven/applicationReleaseAuthenticated=true只表示该函数在调用者给定已保存Docker/前置事实下的关系成立；canExecute=false/requiresHostRecheck=true，不构成可复用安装许可。

该函数尚未接入原两锁覆盖的完整主机观察入口，调用者仍须负责锁、当前应用SHA和容器基线的前后重核；因此整体hostPreflightComplete/readyToInstall等仍未关闭。下一步将此阶段接入原全局双读，再审计剩余预检缺口后进入安装意图/临时拒绝门禁。未实际执行容器命令、数据库查询或生产安装。

新增8项模型测试覆盖双读与保存ID、固定命令/环境/任意脚本拒绝、DB身份/历史/ID晚变、发布SHA/pair不一致、第二次历史/来源漂移、来源失败及坏ID/任意exec拒绝。仅Python3.10 AST/静态名字/方法核对，项目测试待CI。无新依赖包、九helper导入、持久化/CLI变化，无12上下文owner/SCC/债务/依赖图基线变化，未重跑scanner；仅原运行前置命令白名单接线，其余已有函数保持。固定17+Manifest/250/300、私有四文件与三永久门禁保持。三组研究继续暂停、不取消；完整恢复材料、真实安装、Mac入口及统一隔离验收仍OPEN。

## D2 迁移Git对象绑定（源码已合并）

**2026-10-27 当前进度：D2_MIGRATION_GIT_SOURCE_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

迁移纯判定批[PR #3017](https://github.com/sanqin888/sanqinMVP/pull/3017) head `904142b98c9a617b7d10d69010e928abc5493a78` 经[CI #7721](https://github.com/sanqin888/sanqinMVP/actions/runs/40587343957)全绿（4成功/6范围跳过；Release默认Python与3.10各755、Runtime1080、既有C1回归412），合并dev `a1a9a3d04d7210c87e05775b2863f3b446bfcb4d`，无CI修复。原批LOCAL/未运行文字为当时审阅状态，尚未安装。

本批从该dev建立feat/runtime-minimal-migration-source-20261027，新增独立bootstrap内部_installation_migration_source。先复用完整迁移输入一致性判定，再读取准确SHA的Git commit与完整非截断tree（最多100000项），拒绝重复路径、坏名称、链接/非普通blob/坏大小；全部migration.sql的Git blob身份和大小必须与输入库存集合准确相等。逐项读取base64原始blob，核encoding/字段/预算、原大小、Git SHA1及SHA256，拒绝库存自报摘要或遗漏/额外SQL。沿既有单项2MiB/总64MiB及10000项库存预算，不解析/执行SQL，不导入九helper。

只返回原一致性摘要、sourceSha/treeSha与gitMigrationObjectsMatched=true；applicationReleaseAuthenticated/databaseMigrationParityProven/canExecute仍false、requiresHostRecheck=true。此接口只把给定库存/历史与准确Git对象绑定，尚未采集当前镜像或现场DB，也未把调用者提供的SHA当成当前应用版本证明。下一步仍须接保存的当前API容器库存读取、当前成对镜像来源及DB历史双读；完整预检、安装意图/临时拒绝门禁、恢复实物、Mac入口与真实隔离验收仍OPEN。

新增8项模型测试：准确对象/无正文或执行许可、commit/tree错绑/截断/缺失、重复路径/SQL多缺、链接/嵌套名/大小/身份、blob字段/编码/原字节、伪SHA256、历史未决先阻断及SHA/tree项预算。仅Python3.10 AST、静态名字/方法检查和写回核对，项目测试待CI，不把755当本批通过。无依赖包/持久化格式/CLI/既有函数修改，无业务schema或生产操作；依赖图/12上下文owner/SCC/债务基线无变化，未重跑scanner。固定17+Manifest/250/300、九helper及三永久门禁保持；三组研究继续暂停、不取消。

## D2 迁移一致性纯判定（源码已合并）

**2026-10-27 当前进度：D2_MIGRATION_CONSISTENCY_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**

应用环境/网络批已由[PR #3016](https://github.com/sanqin888/sanqinMVP/pull/3016) head `03b3cb2f23cb255d66e15f7d123a2779a2c53e98` 经[CI #7719](https://github.com/sanqin888/sanqinMVP/actions/runs/40586796836)全绿（4成功/6范围跳过，Release默认Python与3.10各745项、Runtime1080、既有C1回归412），合并dev `7f67c9d3da56e3559c08dd44403bb79f7db0cfcc`；未执行生产安装。

本批分支feat/runtime-minimal-migration-consistency-20261027。新增bootstrap内部纯函数_installation_migration_consistency：库存要求非空、名称唯一有序、准确四字段、严格整数大小/两种摘要、最多10000项/单项2MiB/合计64MiB；历史最多20000项，保留完整顺序和rolled-back重复尝试，拒绝failed/未知字段、缺失/修改/重复applied。所有库存迁移必须已应用，首次工具安装不接受普通发布允许的待执行前缀。rolled-back尝试只保留历史，不计为已应用，不因历史残留推断兼容性。

结果只返回输入摘要/计数与inputConsistencyObserved=true，databaseMigrationParityProven=false/canExecute=false/requiresHostRecheck=true。本函数未接入现场观察，不新增命令、Docker exec、CLI或持久化记录；模型输入自洽不证明来自当前镜像、Git或数据库。下一步仍须将准确当前镜像库存、完整Git对象与已有只读历史双读绑定，再收口剩余预检及安装意图/临时拒绝门禁。

新增10项测试覆盖完整输入/摘要/不变性、待执行迁移、缺失修改重复应用、rolled-back保留、坏历史/库存、排序与字段、大小/计数/总预算及历史顺序摘要。仅Python3.10 AST与静态名字审阅，项目测试待CI；未运行生产命令。原全部函数定义/安装许可保持，无新增依赖包或九helper导入、无12上下文所有权/SCC/债务/依赖图基线变化，未重跑scanner。固定17+Manifest/250/300、私有四文件及三永久门禁保持；三组研究继续暂停，不取消。安装、恢复材料、Mac入口与统一真实隔离验收仍OPEN。

## D2 应用环境与数据库网络目标核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_APPLICATION_BINDING_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增四容器有效环境与保存DB网络目标的只读比较，接原双锁、来源和主机双读；已通过PR #3016合并dev。

运行环境/就绪前置批已由[PR #3015](https://github.com/sanqin888/sanqinMVP/pull/3015) 最终head `bfe2517c464c68cdbec872871636f3232d051d3b` 经 [CI #7717](https://github.com/sanqin888/sanqinMVP/actions/runs/40584486112) SUCCESS（4成功/6范围跳过；默认Python与CPython3.10的Release各725，Runtime1080，准确CPython3.12.15既有回归412），无CI修复，合并dev `11deb05597f79b736b2a3a99f5509579a886878c`。下文该批原LOCAL/未运行描述保留为原审阅时点；此证据不代表现场安装或真实隔离验收。

内部_observe_installed_application_binding要求原configuration/Docker/systemd/filesystem/prerequisites全部启用且开关严格bool，旧接口不触发新观察。在原两锁内，两次分别重读固定Compose JSON、已保存完整四容器ID与其image ID，逐项核既有renderedCompose/config/mount摘要与身份后比较；本批唯一新增Docker读取是固定sanq-app_default network inspect，仍用原300s共享monotonic命令截止/单次30s/2MiB及最小环境客户端，无connect/disconnect或任意network参数。

每容器Env为有界唯一KEY=value列表，值保留首个等号后的全部内容；镜像Config.Env默认值合并Compose environment覆盖后，与容器实际Config.Env完整映射相等，缺、多、改、重复键、空赋值缺separator/NUL/坏类型阻断。仅对Compose config JSON的environment值核美元成对后解码$$→$一次；镜像默认与实际Env不解码，原文件/Compose JSON/创建配置均不改。未配对美元阻断而非猜测；正常空字符串和多行值按原样比较。此为模型规则，真实Compose美元往返仍留D4。

DB环境须非空POSTGRES_USER/POSTGRES_PASSWORD、POSTGRES_DB=sanqin_db和PGDATA=/var/lib/postgresql/data；API/worker的DATABASE_URL必须逐字一致，解析后只允许postgresql、db:5432/sanqin_db、无额外query/fragment/控制空白、合法百分号编码，凭据仅解码一次后与保存DB环境相同。web API_UPSTREAM只允许http://api:4000。不把DB环境中的初始凭据当成数据库当前凭据的证明，不进行远程探测或登录写入。

固定网络须本地bridge/default IPAM、项目/default标签、非internal/ingress/IPv6、无额外网络选项；网络Containers全集准确等于保存四ID。核共同64位network ID与独立endpoint ID、IPv4/subnet/prefix/gateway、网络视图和容器视图一致及地址唯一；每容器只有该网络，无HostConfig DNS/搜索/hosts/links覆盖，准确服务alias存在且db/api不得被其他角色占用。未知拓扑原样阻断，不改现网来迎合。结果只给每角色环境SHA256/条目数、DB容器ID及稳定网络身份/端点，不回显环境、URL、凭据或stderr；两次有效网络身份变化仍阻断。

仅新增containerEnvironmentObserved/databaseConnectionTargetObserved=true及摘要；applicationConfigurationObserved/hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven继续false，requiresHostRecheck=true。databaseLoginVerified/databaseMigrationParityProven/fullApplicationConfigurationProven=false：环境与网络目标一致不等于实际使用这些凭据登录、完整应用配置或迁移库存/历史一致。

新增20项离线模型测试，覆盖组合只读/摘要脱敏、$/$$准确一次比较与原件不变、坏Env/重复键/超额清单、每角色实际环境漂移、镜像默认与Compose覆盖、DB必填/本地URL/编码凭据、API-worker不一致/web上游、网络身份/额外端点/主机DNS或hosts/别名歧义、地址/前缀/gateway/IPv6/IPAM、保存ID/config/mount/image晚变、两次合法网络替换、原两锁和晚期维护、旧接口默认不查询/严格开关/无新CLI及固定网络读取白名单与失败。仅静态Python3.10 AST、全局名字/重复方法/unittest.run钩子/空白和差异/读回；项目测试待CI，不把725当本批测试通过。所有Docker/systemd/GitHub/SQL/HTTP/root为模型，未执行现场检查或安装。

归Runtime/Ops独立bootstrap内部原子新增观察能力，不涉及持久化/外部合同迁移；仅新增标准库ipaddress/urllib.parse使用，无依赖清单变更、九helper导入、反向依赖或第二版本权威。已审阅无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。66个既有函数/类定义保持，仅原观察主体加可选分支、Docker白名单多一个固定network inspect；固定17+Manifest/250/300、九helper/三drop-in、私有四文件和公开pack/verify/plan保持。

下一步核当前镜像迁移库存与Git准确对象/数据库历史一致，并收口剩余有效配置和主机预检；之后进入安装意图/临时拒绝门禁。准确原ID停写、手动快照available及完整恢复实物、逐文件安装/交接、D3 Mac薄入口与D4统一真实隔离验收/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、DB写入或生产安装。

## D2 运行环境与就绪/DB只读前置（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_RUNTIME_PREREQUISITES_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增运行环境、固定就绪地址和绑定原DB容器ID的只读历史观察，沿原两锁与来源/文件/Docker/systemd/备份双读；不运行迁移、生成依赖或写安装意图。

备份/宿主目录批已由[PR #3014](https://github.com/sanqin888/sanqinMVP/pull/3014) 最终head `f44df660676c6586d9bfd0de04091f492bdf6ef5` 经 [CI #7715](https://github.com/sanqin888/sanqinMVP/actions/runs/40581035319) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各705、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `a7b461dd8594c8c4497dbc7bf510380b55bd99bc`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或真实隔离验收。

内部_observe_installed_prerequisites仅打开原观察主体严格bool前置开关，必须同时启用既有filesystem及其前置，默认原观察接口保持。固定/proc/meminfo普通root文件、有界64KiB读取，MemAvailable须唯一且≥512MiB；只返回门槛满足，不将正常可用字节变化列为基线漂移。固定/usr/bin/python3 -I -S -B -c仅import json/sys并输出版本/实现/路径/platform，要求CPython 3.10+且3.x、Linux、固定executable、准确字段与整数版本；不加载site/材料或现役Python。这里只观察系统解释器版本，systemPythonProvenanceAuthenticated=false，不恢复自建CPython/依赖证明研究。

新增独立运行前置命令白名单，复用原有界客户端，不放宽原Docker通用读取白名单。唯一docker exec采用本次Docker观察保存的64位DB容器ID，容器内固定/bin/sh -c调用/usr/bin/env -i，仅保留固定PATH/PGCONNECT_TIMEOUT与引号中的原POSTGRES_USER；psql -X -w固定本地/var/run/postgresql:5432、sanqin_db和固定SQL，不能改SQL/容器别名、访问任意exec或发起迁移。SQL为BEGIN READ ONLY、事务内5s statement/2s lock超时，只SELECT数据库名/端口/data_directory/PG15版本/恢复状态/transaction_read_only及最多20001行迁移历史投影，再COMMIT；验证目标身份、非恢复、只读on，历史必须1至20000行且name/64位checksum/完成状态完整，无failed/进行中。不删除rolled-back或重复行，不推断迁移兼容性。

就绪观察仅六个原合同固定GET地址：API 4000、worker 4001、web 3000与sanq.ca的health、API ready、public menu。固定curl --disable禁用curlrc、禁继承代理/自定参数、限制http/https与3s连接/10s总时，响应正文丢弃至/dev/null，只输出状态码且必须准确200，不跟随redirect、不附令牌或改URL。所有子进程仍原300s共享monotonic命令/文件截止、单次30s、stdout/stderr合计2MiB和最小环境，失败仅终止自身客户端组，不操作容器/服务；来源网络规则沿原D1，不扩称全安装被硬限300s。

两次观察比较稳定Python信息、内存门槛、已保存DB ID/身份、迁移投影的完整有序摘要/行数/rolled-back数量及六地址状态；重复历史保留计数，checksum/状态、解释器版本、来源或维护残件晚变阻断。不返回历史正文、SQL业务数据、HTTP正文或stderr。psql前通过固定本地socket和清空PG环境避免把PGHOST/PGSERVICE等继承值当现场数据库，不调用npx/Prisma迁移或依赖安装命令。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅runtimePrerequisitesObserved/databaseHistoryObserved/readinessEndpointsObserved=true及稳定摘要。databaseMigrationParityProven=false、systemPythonProvenanceAuthenticated=false；hostPreflightComplete/installedBaselineObserved/c4StorageObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven及backupRestoreProven仍false、requiresHostRecheck=true。历史完成和HTTP 200不证明当前镜像完整迁移库存与数据库准确一致，也不替代当前应用配置/数据库连接绑定、完整来源或安装意图。预检只读项仍待收口，不生成可复用批准记录/第二版本权威。

新增20项离线模型测试：原锁下组合无写同步/正文不输出/权限恒false、系统Python实现/版本/字段、DB名/端口/目录/版本/只读/恢复状态、失败/空/坏/超限历史、rolled-back和重复行摘要、六地址准确200/无跳转、SQL参数本地socket/清空环境/只读边界与保存ID、任意SQL/exec/URL拒绝、坏JSON/重复/非有限值、两次历史或Python变化、原两锁与晚期维护/来源、默认接口不读前置/严格开关/无CLI、临时内存输入的缺失/歧义/低值/预算与正常波动、固定Python隔离参数、共享真实pipe客户端不继承DB/Python/proxy环境及命令失败。Docker/systemd/GitHub/SQL/HTTP/Python/root/anchor为模型，未实际查询生产或运行项目测试；仅Python3.10 AST、静态名字/重复方法/unittest钩子、60个原定义不变及两处接线、差异/准确读回，不把前批705作为本批结果。

归Runtime/Ops独立bootstrap只读主机预检，无新依赖包/常规helper/反向导入/第二版本权威，未导入九helper、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。原观察函数加可选前置分支，原共用客户端仅新增固定前置命令类别，其余60个既有函数/类保持；固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式和CLI不变。

下一步对齐当前镜像迁移库存/历史、有效应用配置与DB连接绑定等剩余预检合同，完成只读主机预检收口后接安装意图/临时拒绝门禁。准确原ID停写、手动快照available与完整恢复实物、逐文件安装/成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、现场预检或生产操作。

## D2 备份与宿主目录只读核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_BACKUP_FILESYSTEM_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增宿主固定目录、部署磁盘余量及最新本地DB备份的只读核对，沿原两锁和来源/源码/配置/Docker/systemd双读；不备份、恢复、复制业务数据或写安装意图。

systemd预检批已由[PR #3013](https://github.com/sanqin888/sanqinMVP/pull/3013) 最终head `359a1c22400a222f90facbe78480dee914c425ae` 经 [CI #7713](https://github.com/sanqin888/sanqinMVP/actions/runs/40578976996) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各685、Runtime1080、准确CPython3.12.15回归412），无本批CI修复，合并dev `fbbee891fba9820f31f3cf1d859d745286ee49f3`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或真实隔离验收。

内部_observe_installed_filesystem只通过原观察主体的严格bool开关启用，要求原配置/Docker/systemd观察同时存在，默认原接口不读取业务目录/备份。固定从/逐层nofollow目录FD打开/srv、/srv/sanq、uploads/backups及/home、/home/ubuntu、sanq-assets/sounds，核真实目录、root或ubuntu祖先UID/GID、无组/其他写和特殊权限位，backups须ubuntu:ubuntu 0700。uploads/sounds按既有无其他写合同核目录，其实际owner/gid只保存为事实，不擅自chown或宣称无其他writer。每层核读前后FD与原路径inode/owner/gid/mode，部署/opt/sanq所在文件系统须余量至少5GiB；余量只报告门槛满足和设备，不把正常剩余字节波动当身份漂移。

备份目录最多4096项，匹配原sanqin_db_YYYYMMDD_HHMMSS.sql.gz合同，按mtime/ns与名称稳定选最新；最新缺失/坏类型/链接/权限/内容不回退选旧成功。原件nofollow/非阻塞打开，普通单链接、固定ubuntu UID/GID和0400/0600，非空压缩大小≤1GiB。用本机墙钟核0至26h时效，分块完整SHA256原压缩字节，再完整读取gzip（含多member、CRC/末尾错误），非空展开总量≤4GiB；沿原300s monotonic截止逐块检查并结束前重核时效。文件/目录清单读前后完整身份/mtime/ctime必须一致，读取中替换或新备份出现阻断，不改原件、不执行SQL、不生成新备份。时效仅本机时间检查，不恢复可信时间研究或证明跨克隆时间。

全局两次观察还比较最新备份原字节摘要/完整身份与宿主目录稳定身份；相同字节换文件inode、挂载目录被替换或维护/来源晚变仍阻断。目录仅核身份/权限，不递归盘点uploads/sounds，正常营业新增文件不因目录mtime变化被误判替换，也不宣称目录内容已快照。只返回固定路径/元数据、备份名称/摘要/字节数，不返回SQL正文或复制数据。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅新增hostPersistentDirectoriesObserved/backupIntegrityObserved=true及filesystem摘要；backupRestoreProven=false，内部restoreProven=false。hostPreflightComplete/installedBaselineObserved/c4StorageObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven仍false、requiresHostRecheck=true。gzip完整和26h时效不等于SQL可恢复、全量VM恢复、DB业务一致性或AWS快照available；DB卷的Docker绑定观察不扩称宿主卷inode/全部C4证明。内存/系统Python与剩余就绪/DB只读前置尚未完成，观察结果不持久化成安装票据或第二版本权威。

新增20项离线模型测试：原两锁下组合只读/无写同步/秘密不输出、最新选择与坏最新不回退、旧/未来/缺备份、截断/坏CRC/空payload/尾部损坏、多gzip member完整摘要、压缩/展开/目录项预算、同名目录/FIFO/软硬链接、私有权限/只读/owner/gid、root/ubuntu/data目录权限与缺失/链接不修复、低磁盘、正常上传及余量波动不致误报、起始/块间monotonic耗尽、同字节备份替换/读中新清单、两次目录替换、原锁与晚期维护保留、默认路径不读数据/严格开关/无CLI及固定根元数据。临时真实文件/gzip/目录/锁，Docker/systemd/GitHub/root/anchor/容量为模型；未运行项目测试，仅Python3.10 AST、静态名字/重复方法/unittest钩子、55个既有定义不变及唯一观察函数接线、差异/准确读回，不把前批685当本批通过。

归Runtime/Ops独立bootstrap只读文件预检，复用标准库gzip/hash/FD与原来源和锁方向，不导入九helper或执行现役/目标Python；无新依赖包/常规helper/反向导入/第二版本权威或12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式和CLI保持，原观察函数仅加可选filesystem分支，其余55个既有函数/类定义不变。

下一步补本机运行环境/内存及剩余就绪与DB只读前置，完成主机预检收口后接安装意图/临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移或现场生产操作。

## D2 systemd有效配置与原件只读核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_SYSTEMD_BASELINE_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部systemd初次安装预检，沿原两锁、来源/源码/配置/Docker双读流程，核四个有效unit、未决reload/override和旧备份unit实物；没有安装/重载/停启服务或维护marker写入。

Docker/挂载批已由[PR #3012](https://github.com/sanqin888/sanqinMVP/pull/3012) 最终head `f20ede98945ae6ea2f740804f389d59410b7ac9c` 经 [CI #7711](https://github.com/sanqin888/sanqinMVP/actions/runs/40577327857) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各664、Runtime1080、准确CPython3.12.15回归412），合并dev `ca0507f522a6bb10f982f0e0e9746a6d902a62fc`。首次CI #7710因测试夹具run覆盖unittest.TestCase.run而中断；同分支仅将模拟方法及引用改名observe_command，生产代码/门禁未放宽。下文原LOCAL/未运行或修复待核仅为原审阅时点，仍未安装/真实隔离验收。

内部_observe_installed_systemd要求同时启用原配置/Docker采集，严格bool开关，默认已有文件/Docker观察不查询systemd。只允许/usr/bin/systemctl --system show固定docker.service、docker.socket、sanq-backup.service、sanq-backup.timer及固定属性全集；拒绝任意unit/属性/远端参数、daemon-reload/stop/start。原Docker客户端提取为共同有界只读客户端，保留原流读取/超时/仅结束自身CLI组主体与最小环境，systemd不继承DBUS_SYSTEM_BUS_ADDRESS/SYSTEMD_HOST等跳转。共用原300s Docker/manager命令截止、单次30s、stdout/stderr合计2MiB；每份show另核64KiB、准确键全集、无重复/未知/缺失键，原始命令属性只摘要，不回显。

有效unit必须loaded、NeedDaemonReload=no、无任何已加载DropInPaths且非masked/未知enable状态。Docker fragment只接受原/lib或/usr/lib的vendor路径别名，backup两unit只接受/etc/systemd/system固定原路径，其他完整override拒绝；Docker service active/running，socket active/listening且只触发docker.service。备份service须inactive/dead、ubuntu用户/默认或ubuntu组、0077/oneshot、准确无忽略失败的/home/ubuntu/backup-db.sh单一启动命令，无额外pre/post/stop-post；timer须active/waiting或inactive/dead且只触发sanq-backup.service。读取状态不证明当前维护门禁已加载。

固定/etc/systemd/system逐层root-owned/root-group、无组/其他写或特殊权限位及nofollow目录FD。旧sanq-backup.service/.timer须普通单链接root文件、有界读与完整FD/路径元数据重核；service字节必须等于旧已封存Runtime的原成员，timer原字节/元数据只观察摘要，不补造来源。拒绝本地docker.service/.socket文件（含悬空链接），四unit .d、service.d/socket.d/timer.d及sanq-前缀目录必须不存在或真实可信空目录；任何未知文件、预留80-sanq-maintenance.conf或部分残件原样保留并阻断。读loaded属性前后都重读磁盘原件和目录身份，全局两次观察再比较稳定unit属性摘要；相同字节换inode、目录或有效unit状态变化仍阻断。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅新增systemdObserved=true及四unit稳定属性/摘要、两备份unit原件摘要和预留门禁不存在的事实；maintenanceGatesLoaded/backupIntegrityObserved、hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven保持false、requiresHostRecheck=true。vendorUnitBytesAuthenticated/backupTimerSourceAuthenticated=false：只观察加载路径/属性及本地timer实物，未扩展到OS来源研究或宣称timer有封存Git来源。尚未核备份gzip/时效、宿主挂载目录/资源及剩余就绪/DB项，不把unit空闲当成停写/快照或恢复就绪证明。

新增21项离线模型测试，使用临时真实root模型文件/目录及原锁，覆盖组合只读/无写同步、vendor路径别名和空闲timer、load/reload/masked/未知loaded drop-in、完整override、Docker稳定状态与socket触发目标、忙碌backup与timer错误、有效用户/组/UMask/Type/单一命令/hooks、属性重复/缺失/未知/预算、service旧归档字节匹配、缺失/链接/硬链接/权限、三预留或其他/类型级/前缀drop-in残件与可信空目录、悬空本地Docker override、同字节替换/两次有效状态漂移、原两锁跨度与晚期维护、默认路径不查询systemd、严格开关/读白名单/无新CLI、固定anchor走向/元数据及共享真实pipe客户端最小环境。systemd/Docker/GitHub/root/固定anchor为模型，未实际调用管理器或运行项目测试；仅Python3.10 AST、静态名字/重复方法/禁止覆盖unittest.run钩子、43个既有定义不变、root读取主体及有界客户端主体AST等价、差异/准确读回，不把前批664当本批通过。

归Runtime/Ops独立bootstrap只读主机预检，无新依赖包/常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。原root文件读取提取共用主体、原Docker客户端提取共用主体并仅扩固定读取命令分派，原观察函数加可选systemd分支，其余43个既有函数/类保持；不导入九helper或执行现役/材料Python。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式及CLI不变；timer仅外部现役观察，不加入原17或变成第18成员。

下一步接备份完整性/26h时效、宿主uploads/sounds/backup目录实物与资源及剩余就绪/DB只读项；全部前置满足后再接安装意图/临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、现场预检或生产操作。

## D2 Docker/Compose与实际挂载只读核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_DOCKER_BASELINE_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部Docker/Compose只读观察，在原两锁与来源/源码/配置双读流程内，核当前四容器角色、健康和完整身份、实际应用镜像封存digest/OCI revision，以及DB卷和持久挂载。没有安装入口、维护意图或生产操作。

本批首次[CI #7710](https://github.com/sanqin888/sanqinMVP/actions/runs/40577015596) 在默认Python离线Release套件发现测试夹具将模拟Docker方法命名run，覆盖unittest.TestCase.run，套件于该类前中断。同分支仅将夹具方法及引用改为observe_command，生产代码/门禁不变；最终修复head与CI #7711/合并记录见上文；原待核仅为修复提交前时点，不把640或静态检查当本批通过。

配置原件核对批已由[PR #3011](https://github.com/sanqin888/sanqinMVP/pull/3011) 最终head `2c785b95396dfe88bff45840f8e3d95bb6f378b3` 经 [CI #7708](https://github.com/sanqin888/sanqinMVP/actions/runs/40575133829) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各640、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `12f3f840387229a22adf62035f486bcb63ae36e4`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或完成真实隔离验收。

内部_observe_installed_docker只打开原观察主体的严格bool Docker/config开关；默认两种文件观察均不调用Docker。固定/usr/bin/docker --host unix:///var/run/docker.sock，白名单仅info、固定项目Compose config --environment/JSON、项目ps全量完整ID、准确容器/image ID inspect及原sanq-app_pgdata volume inspect；不能run/create/start/stop/pull/exec/build或传入任意命令/端点。拒绝继承的Docker端点覆盖，子进程仅固定最小PATH/LANG/本地endpoint环境，不转发GitHub令牌/环境SHA或秘密，不用shell。原状态锁跨度保持。Docker命令共享300s monotonic截止、单次至多30s；selectors并发读取stdout/stderr、合计2MiB上限，失败/超时只结束自身只读CLI进程组，不操作业务容器，stderr不回显。来源网络读取仍沿原D1规则，不宣称全部安装预检被300s全程硬限。

核本地Linux/amd64引擎且live-restore=false、Swarm inactive；Compose项目/准确四服务/所需非空环境和应用SHA，展开内容仅摘要、不重写$/$$。当前应用独立准确paired seal核实际API/web image ID、RepoDigests及OCI revision，容器允许当前tag或该准确digest声明，API与worker实际image ID一致。项目所有容器含已停止对象必须恰好api/ubereats-worker/web/db四角色，完整ID唯一且inspect相同，均稳定running/healthy、无paused/restarting/dead/privileged；核原restart策略及on-failure计数、实际命令/entrypoint与准确展开配置或已观察镜像默认值。DB只核已有对象/镜像ID及postgres:15-alpine声明，不额外宣称其来源证明。

原sanq-app_pgdata须local driver/scope、无额外驱动选项、准确项目/卷标签和引擎卷路径；DB挂载须该卷与对应Source、固定数据目标及RW=true。API/worker仅原/srv/sanq/uploads读写bind，web仅原sounds路径只读bind；错误/额外挂载拒绝。双读比较准确容器/镜像ID、策略、restartCount/StartedAt、配置/挂载/展开内容/卷摘要、稳定引擎身份与当前seal；不比较正常变化的健康检查日志。容器或来源晚变、额外对象和维护残件阻断，不自动重试/清理记录。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅containersObserved/composeExpansionObserved/containerMountsObserved/currentImagePairBound=true并返回稳定观察/摘要；applicationConfigurationObserved/applicationReleaseAuthenticated/c4StorageObserved/systemdObserved、hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven保持false、requiresHostRecheck=true。当前镜像仅沿原paired seal绑定，不等于全套当前main/CI/就绪证明；未核容器环境与Compose美元插值完整等价，未核宿主路径实物/资源/备份/systemd/SQL历史或公共就绪。返回结果不是第二版本权威、恢复包、停写证明或安装票据。

新增24项离线模型测试，覆盖锁内组合及秘密不输出/无写同步、当前digest声明、engine/live-restore/swarm/platform、Compose必要环境/重复/SHA/角色与镜像、额外/缺失/短/重复ID、错role/project/ID、健康/运行/privileged、实际digest/revision/image平台、API/worker同image、命令/策略、挂载目标/源/RW/额外对象、卷选项/身份、忽略健康日志但比较lifetime、双读健康替换、原两锁与晚期维护/paired seal变化、重复/非有限JSON与预算、默认文件路径不读Docker/严格开关和无CLI；客户端用真实可丢弃pipe/selectors、Popen/clock/root模型核白名单、最小环境、端点拒绝、输出超限/错误/编码/超时与仅kill自身CLI组。Docker/GitHub及固定anchor为模型，没有运行真实Docker/systemd/SSH或测试项目；仅Python3.10 AST、静态名字/重复方法、40个原定义不变及原观察函数接线审阅、差异/准确读回，不把前批640计作本批通过。

归Runtime/Ops独立bootstrap只读主机采集，增加selectors/signal/subprocess/time标准库；不导入九helper或执行现役/材料Python，无新常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/四私有材料格式及CLI保持，只有原观察函数加可选Docker分支，其他40个既有函数/类定义保持。

下一步补systemd有效units/override和原三外部文件事实、备份完整性/新鲜度、宿主挂载目录与资源及剩余就绪/DB只读项，全部前置满足后再接安装意图/临时拒绝门禁。准确原ID停写、手动快照available与完整恢复实物、逐文件安装及成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无新依赖包/业务schema/迁移或现场生产操作。

## D2 配置原件只读核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_CONFIGURATION_FILES_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部配置原件只读观察：与原17源码核对共用原job/计划锁和来源前后复核，新增.env、唯一发布state及C4标记的原字节/元数据一致性检查。只返回摘要，不写安装意图、不安装或停服务。

现役Runtime源码核对批已由[PR #3010](https://github.com/sanqin888/sanqinMVP/pull/3010) 最终head `0824f2a0e14c956673903ae911f24a252b23de07` 经 [CI #7706](https://github.com/sanqin888/sanqinMVP/actions/runs/40573749428) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各620、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `b5bdddf4dba5fe0ee06ef781619c32b03d559093`。下文该批原LOCAL/未运行仅为原审阅时点，仍未现场安装或真实隔离验收。

内部_observe_installed_configuration仅通过原_observe_installed_runtime的严格bool内部配置开关，复用原来源、完整17/Manifest双读、材料读回、空维护/finished jobs及原两锁；默认源码观察仍不读取配置。固定真实Runtime根下仅三个白名单文件，nofollow/非阻塞FD，有界读取并核前后FD/路径完整身份。按固定ubuntu账户UID/GID核.env、按root:root核唯一state，均普通单链接且0400/0600；C4标记沿原root-owned无其他写及正确内容合同。缺失、链接/硬链接、错权限/owner/gid或读中变化阻断，不修复。

环境文件原字节保持LF/CRLF、引用、密码及$/$$；不执行dotenv/shell、不扩展Compose或重新转义值。SANQ_IMAGE_SHA要求原controller的唯一裸准确SHA行，重复/export/缩进别名、NUL/孤立CR和坏编码拒绝。唯一state严格六字段、整数schema=1、active/readiness-verified或rolled-back/rollback-verified、准确current/previous及UTC时间格式，current须与.env一致；pending/未知/错完成原因不从.env修复。接受旧controller的+00:00与新Z格式，时间格式检查不证明可信时间。Runtime来源SHA与应用current独立，无第二份current/previous权威。

配置与源码在同一原两锁内经来源刷新前后双读，原字节、inode、权限、账户身份变化均阻断，即使.env/state同时变成另一组相互一致值也不能沿用旧观察。结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅增加configurationFilesObserved=true及三个文件摘要/元数据、state中的应用SHA/phase；不返回原秘密、state正文或完整环境。applicationConfigurationObserved/composeExpansionObserved/applicationReleaseAuthenticated/c4StorageObserved/containersObserved/systemdObserved、installedBaselineObserved/hostPreflightComplete/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven均false、requiresHostRecheck=true。C4标记内容正确不等于真实卷/目录已验证，观察结果不持久保存为安装许可/恢复包。

新增20项离线模型测试：三版本身份独立与秘密不输出/无写同步、原CRLF/$/$$不变、rolled-back与两种UTC、环境重复/别名/引用/坏编码、配置缺失及无修复、state未决/不一致/坏整数/原因/时间/缺字段/重复键、C4内容、私有权限/只读/特殊位、三文件链接/硬链接、ubuntu账户/owner/gid、空/超限、同字节替换及一致配置成组变化、读中秘密变化、原锁跨度与竞争、晚期来源/维护残件、默认源码观察不读配置、严格bool与无新CLI/任意路径。临时真实文件与锁，GitHub/账户/anchor/root为模型；项目测试未运行，仅Python3.10 AST、静态名字/重复方法、37个既有定义不变及唯一观察函数接线审阅、差异/准确读回核对，不把前批620用作本批结果。

归Runtime/Ops独立bootstrap文件观察，仅新增标准库pwd依赖；不加载现役/材料Python、不导入九helper，无新常规helper/反向导入/第二版本权威或12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式及CLI保持；原_observe_installed_runtime复用主体，仅加内部可选配置双读，其他37个既有函数/类定义保持。

下一步接真实Docker/Compose展开、容器完整ID/镜像/挂载、备份与systemd/本机环境的只读预检；全部前置完成后再写安装意图并加载临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离及生产材料仍OPEN。三组研究继续暂停、不取消；本批无依赖包/业务schema/迁移变更、实际主机预检或生产操作。

## D2 现役Runtime源码只读核对（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_INSTALLED_RUNTIME_OBSERVATION_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部只读现役源码核对：持原job/计划锁，刷新保留材料的来源与工具差异，逐字节核现役17+Manifest并重读身份。仅首次工具安装基线，已有九辅助件或Runtime目录内bootstrap（含悬空链接）要求另审，不覆盖；尚无主机安装或root CLI。

D2私有材料交接批已由[PR #3009](https://github.com/sanqin888/sanqinMVP/pull/3009) 最终head `078306e9e0dda594d283ee133129027c5832f4c8` 经 [CI #7704](https://github.com/sanqin888/sanqinMVP/actions/runs/40570561979) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各600、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `6f2378f23bfb80192f8f4f965daefccee98f8d4d`。下文原LOCAL/未运行仅为该批原审阅时点；源码CI不代表安装或真实隔离验收。

内部_observe_installed_runtime只接受已保留的准确retention-id，在原两锁下拒绝维护残件及未完结job；重新认证旧归档/目标kit、准确来源和受保护差异。固定/opt/sanq/runtime真实目录，逐层nofollow目录FD、root:root及无组其他写/特殊权限位；17成员和runtime-release.json均普通单链接、有界读取、核owner/gid/mode与读前后FD/路径身份，原17逐字节等于旧已封存归档，Manifest严格无重复键且规范值含整数类型一致，允许原JSON排版并单列实际原字节摘要。全程不执行/import现役或目标Python。来源刷新后第二次读完整文件/目录身份，再核私有材料及空维护/finished jobs；同字节换inode、并发变化或来源失效亦阻断，不写修复或完成记录。

结果仅INSTALLED_RUNTIME_FILES_OBSERVED、installedRuntimeFilesObserved=true；installedBaselineObserved/hostPreflightComplete/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven仍false、requiresHostRecheck=true。旧Runtime sourceSha独立于当前应用SHA；不读取.env/唯一state/C4、不观察Docker/DB/挂载/备份/systemd或宣布无override。三drop-in原件/缺失事实仍待系统预检，九辅助件不存在只是初次安装冲突检查，不能充作完整恢复包或安装票据。函数只返回摘要/元数据，不保存或清理记录，不新建目录、不fsync、不停服务。

新增20项离线模型测试，临时真实文件/目录/锁覆盖旧17逐项变更、目标字节冒充旧字节、Manifest错值/布尔/重复键及原排版、缺失/超限/空文件、目录/文件/悬空链接和硬链接、权限/owner/gid/root、已有辅助件/安装器冲突、同字节换inode/读中改写/目录换位、晚期来源/保留原件/维护/job变化、两原锁覆盖及竞争、缺失身份不建目录、无写入/同步和无CLI。GitHub/root身份与固定anchor为模型；未运行项目测试，仅Python3.10 AST、静态名字/重复方法、原函数等价及差异/读回核对，不将前批600用作本批结果。

本批归Runtime/Ops独立bootstrap只读文件观察，沿installer→原D1来源校验/标准库FD方向；不导入九helper、无新常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in及D1/D2私有材料格式不变，D1 CLI与原私有材料函数主体保持。

下一步补.env/唯一state/C4、实际容器完整ID/镜像/挂载/备份及systemd/本机运行环境预检，全部前置满足后才接安装意图/临时拒绝门禁；后续准确原ID停写、手动快照available与完整恢复实物、逐文件安装及成功交接、D3 Mac薄入口、D4统一真实隔离和生产材料仍OPEN。三组研究继续暂停、不取消；无依赖/业务schema/迁移、现场预检或生产操作。

## D2 私有材料交接（2026-10-27，源码已合并）

**2026-10-27 当前进度：D2_PRIVATE_MATERIALS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**独立installer新增内部root私有材料交接与只读观察：复制前后重新核D1来源/工具差异，在固定状态树持原job/计划锁，create-only保存材料包、旧Runtime原归档及准确保留记录，逐文件同步/读回。无root交接CLI、主机安装入口、维护marker或units变更。

D1材料与只读核验批已由[PR #3008](https://github.com/sanqin888/sanqinMVP/pull/3008) 最终head `3bef681194eaa49868eb20bc6190af25fbf9d973` 经 [CI #7702](https://github.com/sanqin888/sanqinMVP/actions/runs/40566184983) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各574、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `40aaf51b17eb738266990a9b8e5e230448164e90`。原LOCAL/未运行是原审阅时点；仍未安装/真实隔离验收。

仅由独立审阅bootstrap的内部_retain_verified_materials调用，先重新验证准确kit/原归档/主线与工具差异，再检查固定/opt/sanq逐层owner/gid/无组其他写和nofollow目录FD。仅对缺失的deploy-state及jobs/plans/maintenance/installations建root:root 0700；已有类型/权限不符拒绝，不修复。写前按目标文件系统保留5GiB加最大32MiB材料与元数据空间，低空间不新建；只读查询不因空间不足被禁止。原jobs/.release.lock→plans/.prepare.lock非阻塞加锁、核同inode、同步并始终保留锁文件。维护任意残件、未完结/坏job或竞争阻断；已完成READY/BLOCKED原件按原格式核对保留。

私有材料按内容身份存/opt/sanq/deploy-state/installations/<64位retention-id>/，固定四文件retaining.json、delivery-kit.tar.gz、current-runtime-archive.tar.gz、retained.json均root:root 0600/单链接。先耐久保留意图和两份输入，锁内再读来源、重核空维护/finished jobs，最后写MATERIALS_RETAINED；每项O_EXCL、完整写入、文件/目录fsync及准确读回，未知不删残件、不覆盖或重试。该意图仅指材料复制，不是maintenance/active.json或安装许可；只读_inspect_private_materials重读完整材料/规范hash记录并刷新来源，即使看见完成记录也只返PRIVATE_MATERIALS_OBSERVED、operationSuccessProven=false。

保留记录绑定的是提供的旧Runtime原归档来源，不是主机当前应用或已安装版本；requiresHostRecheck=true，hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction均false。root私有复制不执行/import材料中代码，不观察或修改.env/state/原17/容器/DB，不宣称维护或停写生效。D1 pack/verify/plan的函数及CLI主体保持，仅增加内部材料函数；不会从用户可写staging提权执行目标代码。

新增26项离线模型测试，覆盖真实临时私有目录/文件/元数据/fsync与原两个OS锁及inode、root拒绝/源失败/差异超范围、低磁盘、坏权限/owner/gid/目录或文件链接、维护/job残件、原生成器READY/BLOCKED互通、未完结/错schema/时钟/错误码job、竞争/重复不可覆盖、短写/复制未知/最终记录未知/来源晚变、规范记录或材料篡改、只读查询不清其他维护/不自动建目录及无root/apply CLI；固定真实anchor走向为系统调用模型，GitHub/容量/root身份亦为模型。实际/opt/sanq、目标VM、systemd/Docker/SSH/SIGKILL及恢复未执行。仅Python3.10 AST、静态名字/重复方法、D1原函数等价和差异/读回核对，项目测试未运行，不把前批574当本批结果。

归Runtime/Ops独立bootstrap私有交接，沿installer→原D1来源核验和标准库FD/flock方向；不导入九辅助件，原job格式仅独立只读识别，无新版本权威/helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九常规helper/三永久drop-in、D1材料格式保持，新增权限面只在源码中，未现场安装或授权生产执行。

本批仅D2第一段私有材料交接，不代表D2安装器完成。下一步在独立bootstrap内接现役主机只读预检，再接安装意图/临时拒绝门禁、准确原ID停写/手动快照available、旧工具恢复实物及逐文件安装/成功交接；D3 Mac薄入口、D4统一真实隔离与生产材料仍OPEN。无依赖/业务schema/迁移或生产操作；三组研究继续暂停、不取消。

## D1 惰性材料与只读核验（2026-10-27，源码已合并）

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / HOST_INSTALL_NOT_IMPLEMENTED / NOT_INSTALLED。**新增独立交付工具ops/release/install_minimal_executor.py，仅pack/verify/plan。复用原17归档封存、准确main/CI/发布及固定Git对象，惰性材料含原归档、17+9+bootstrap共27份源码和三固定模板；重新核验来源后只输出材料/差异观察，所有安装/执行权限标志false。

交付合同已由[PR #3007](https://github.com/sanqin888/sanqinMVP/pull/3007) 最终head `5a703b4b4a309731f68a913ef42a271049eadd85` 经 [CI #7700](https://github.com/sanqin888/sanqinMVP/actions/runs/40562348239) SUCCESS（仅ci-change-scope成功，其余9作业按文档范围跳过；无Release/Runtime测试重跑），无CI修复，合并dev `43d270d0e6d290a95eaa2732918edcbec040c906`。文档合并不代表installer或生产验证完成。

D1由独立审阅的bootstrap运行，不import/exec材料包内Python。先核同准确S的最新main CI/成对seal及历史归档独立摘要/同publish，再另核Manifest原ciRunId的准确main/push成功；原CI与后续成功重跑ID分别报告。完整commit/tree/blob逐路径核27份普通文件及SHA1 Git对象/大小/SHA256，拒绝截断树、错对象和缺件；原17字节还须与已封存归档一致。源码获取后重新读来源，变化阻断。三drop-in采用固定文本，并以AST核已验guard常量语法，不求值或加载目标代码。

传输kit固定32个普通文件成员（原归档1、源码27、模板3、delivery.json 1），规范清单仅作清点，不能自证来源。拒绝多缺/重复/链接/路径绕行/PAX或sparse等非预期成员、坏JSON及篡改；压缩20MiB、展开总量48MiB，单源码2MiB/原归档12MiB/清单64KiB上限。verify重新从可信GitHub核全部字节，不采信包内hash。pack只由非root CLI向安全的操作者目录create-only写0600材料，拒绝生产/系统路径；同步或读回未知保留实物，不覆盖/重试。verify/plan只读材料/来源，无生产目录/状态/units变更。

plan只比较提供的旧/新已验Runtime归档，要求准确主线方向；首次仅两个部署源差异在已定范围，其余列NEEDS_PLATFORM_REVIEW。它不读取现役VM或宣称旧归档等于已安装字节，installedBaselineObserved=false、requiresHostRecheck=true，Manifest摘要明确是规范JSON摘要；readyToInstall/canExecute/authorizedToMutateProduction始终false。不能将计划作为后续安装票据。

未安装源码接口：pack --source-sha S --runtime-archive <原归档> --output <新材料文件>；verify --source-sha S --kit <材料文件>；plan --source-sha S --kit <材料文件> --current-source-sha <旧Runtime来源> --current-runtime-archive <旧原归档>。它们仅准备或审阅操作者材料，不提供host apply；实际生产S/归档尚未选定，不能据此在现役VM复制单个源码运行。

新增30项离线模型测试，覆盖确定性材料/17+9+bootstrap与三模板、实际checkout清单/guard语法一致、原CI与最新CI、封存晚期漂移、错/重包归档、严格Manifest整数/重复键、Git树/普通文件/完整blob/350个无关文件、模板变化、自洽篡改kit无效、多缺/重复/路径/链接与预算、差异范围/工具降级拒绝、0600/create-only/链接/不安全父目录/生产路径/同步未知，以及CLI只路由材料、拒绝root pack和install/apply/execute、错误脱敏。GitHub/CI为替身，临时文件实物；未访问实际网络/容器/DB/管理器。仅Python3.10 AST、静态名字/重复方法/空白/guard常量语法与差异读回核对，项目测试未运行，不把前批544或CI #7700作为本批测试结果。

独立交付工具归Runtime/Ops材料清点与只读核验，依赖已审阅build_bundle/versioned_release_contract/release_contract，不导入九辅助件，不由task导入或自更新。未修改既有执行主体、Bundle/schema/CI/publish/权限，无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

D1本地源码尚未远端交付；D2主机安装、独立bootstrap root落地/临时门禁/恢复材料/逐文件交接、D3 Mac薄入口、D4统一真实隔离验收及生产材料仍OPEN。当前打包器来自操作者独立审阅的bootstrap，材料包不能认证正在运行的验证器自身；后续root阶段必须重新验真，不能提权运行用户staging。17+Manifest、250/300旧guard、九常规helper/三永久drop-in数量保持，无新依赖/业务schema/迁移或生产操作，三组研究继续暂停、不取消。

## 原交付合同审计记录

以下为原合同审计时点；D1当前进展以上文为准，主机安装阶段尚未实现。

日期：2026-10-27。审计基线：dev `d1768dbd5af4375467d6e998dd7e031665b6f306`。

**CONTRACT_MERGED_DEV / SOURCE_AUDITED / INSTALLER_NOT_IMPLEMENTED / NOT_INSTALLED。**

本合同完成第三批开始前的文件边界和过渡顺序核对，供后续 pack/verify/plan 与有限 installer 实现使用；本文描述的安装阶段、目录、临时门禁和材料格式均尚未实现或执行。本次没有读取生产主机现状，没有选定生产目标 main SHA、归档摘要或快照 ID。生产动作仍需按准确材料另行授权。

普通应用发布、工具安装分开进行。日常发布继续以计划与确认的 1–2 次操作为目标；以下一次性平台过渡不会被塞进每次应用更新。C1 来源/输入固定/受保护加载研究、自建 CPython 3.12.15 完整依赖证明、R2 离机 CAS/CA/CRL/Enrollment/可信时间/跨克隆防护继续暂停、不取消。

## 1. 已核实的代码事实

| 证据 | 核实结果 | 交付含义 |
| --- | --- | --- |
| [build_bundle.py](../../ops/runtime/build_bundle.py) 的 SOURCE_FILES、manifest_for_proof、verify_bundle_bytes | Bundle 固定 17 个源码成员加 runtime-release.json；manifest 内 sourceSha、两镜像与 CI/publish 绑定 | 不加第 18 成员，不把辅助件伪装成旧 Manifest 成员 |
| [publish-images.yml](../../.github/workflows/publish-images.yml) | 准确 main CI head 构建镜像及原 Runtime 归档，上传后封存归档 SHA256，再发布成对 seal | dev CI 通过不是可安装来源；原归档必须保持原字节 |
| [runtime_trust.py](../../ops/runtime/runtime_trust.py)、[versioned_release_contract.py](../../ops/runtime/versioned_release_contract.py) | 前者公共 verify 当前绑定最新发布，后者有历史 exact 版本校验 | 已审阅目标被更新的 latest 超越时不得换包；准确历史验证须复用已有规则 |
| [stage_bundle.py](../../ops/runtime/stage_bundle.py) | plan/stage 只做惰性 staging，不切换现役树、不安装外部 units | staging 成功不能宣称已安装或取得生产写入许可 |
| [plan_versioned_install.py](../../ops/runtime/plan_versioned_install.py) | 返回非执行提案，含 /opt/sanq/releases 的旧提议 | 不能把旧提案当现成 installer；本项目保持真实 /opt/sanq/runtime，禁止改为 symlink |
| [deploy_release.py](../../ops/release/deploy_release.py) 的 runtime_manifest、ensure_repo_location | 全验 root-owned 17+Manifest；Runtime 来源与当前应用 SHA 独立 | 安装工具不改当前应用 SHA/.env/state；至少 controller 与 release_contract 的受保护源变更必须走正式归档过渡 |
| [protected_config_snapshot.py](../../ops/backup/protected_config_snapshot.py) | 固定 RUNTIME_SOURCE_MEMBERS 为原 17；配置材料不是九辅助件和 systemd 外部文件的完整恢复包 | 一次性安装必须另外保存辅助件/三 drop-in/状态目录实物和“原先不存在”事实，不改其固定清单来假报全量恢复 |
| [deployment_plan_store.py](../../ops/release/deployment_plan_store.py)、[release_job.py](../../ops/release/release_job.py) | 运行时不 mkdir/chown；私有目录 root:0700、记录/锁 0600，锁 inode 不主动删除 | 目录由 installer 显式建立/核对；既有状态和锁不得重置 |
| [maintenance_guard.py](../../ops/release/maintenance_guard.py) 的 DROPINS、check_startup、_installed_gate | 三份准确永久门禁；启动检查遇任意维护目录残留拒绝；正式 gate 校验已加载属性及 live-restore/swarm | 安装过程不能假定尚未齐备的工具已经提供完整门禁；临时拒绝门禁须先独立生效 |

以上为准确源码静态核对。现场系统 Python、Docker/Compose/systemd 版本、现役 17 差异、override、真实挂载与服务状态仍须在隔离验收和生产预检时实测。

## 2. 固定交付集合

### 2.1 原 Runtime 归档：17+Manifest

保持原 build_bundle.SOURCE_FILES 全集和 runtime-release.json 字段合同。以一个已经 main CI、成对镜像发布及归档封存成功的准确 SHA **S** 为目标，保留原归档原字节、归档独立 SHA256、CI/publish run 和全部来源响应。

首次最小工具过渡按“工具变更”审阅：允许的受保护执行源变更先限于 ops/release/deploy_release.py 和 ops/release/release_contract.py。必须逐项比较真实旧 17 与目标准确 17，不能据此前源码批次推断只有这两项差异。其余成员若有不同，停止并列出准确对象及影响后另审；尤其 Compose/readiness、备份脚本/unit/sudoers变化不自动随工具更新放行。不能手改新旧 Manifest 或扩大 250/300 阈值。

### 2.2 九个常规运行辅助件

以下各文件均来自同一准确提交 S，安装在 /opt/sanq/runtime/ops/release/，不进入原 17 清单：

| 文件 | 所有职责 |
| --- | --- |
| deployment_plan.py | 纯计划、SQL/兼容确认和运行合同 |
| deployment_plan_store.py | 私有 typed 原件存取、计划锁 |
| collect_deployment_plan.py | 现场采集、准确来源/镜像/SQL及审阅 CLI |
| release_job.py | 只读预检 job、原任务锁 |
| maintenance_guard.py | 维护记录、门禁和保存 ID 的失败收尾 |
| migration_container.py | 单一迁移对象配置、退出与历史校验 |
| start_candidates.py | 保存候选 ID 启动及就绪 |
| finalize_candidates.py | 唯一发布状态交接、原策略恢复与最后清标记 |
| release_task.py | 异步提交、管理器上下文、阶段编排和联合观察 |

文件目标 root:root、0644，父目录 root-owned 且无组/其他写权限，不允许链接、额外硬链接或路径重定向。用 /usr/bin/python3 -B 调用，无需赋予脚本可执行位。固定路径、辅助件互相导入、API 签名与同版本字节须一起验真；签名检查只是额外门禁，不能替代完整文件哈希。

一次性 installer/Mac 薄入口属于独立交付工具，不算第十个常规辅助件，不进原 17，也不由普通发布任务调用或自更新。

### 2.3 三个永久 systemd drop-in

固定文件名均为 80-sanq-maintenance.conf，目标目录为 /etc/systemd/system/<unit>.d/，root:root、0644；父目录 root:root、0755。永久内容逐字采用同提交 maintenance_guard.DROPINS，不从不受信输入指定 unit、路径或命令。

| unit | 永久作用 |
| --- | --- |
| docker.service | ExecStartPre=/usr/bin/python3 -B /opt/sanq/runtime/ops/release/maintenance_guard.py check-startup |
| docker.socket | ConditionPathExists=!/opt/sanq/deploy-state/maintenance/active.json |
| sanq-backup.service | 同一 ConditionPathExists；ExecStartPre=+ 加固定 startup guard |

不新增常驻服务、timer、sudoers/NOPASSWD、远程 root launcher 或生产云凭据。应用任务仍为原 transient unit。未知额外 drop-in、完整 unit override 或同名文件冲突均阻断，不覆盖它们来迎合门禁。

### 2.4 私有状态与恢复材料

| 固定位置/对象 | 安装规则 |
| --- | --- |
| /opt/sanq/deploy-state 与 plans、jobs、maintenance 子目录 | root:root、0700；不存在才在已核验真实父目录中显式创建；已有权限/类型不符先拒绝，不自动修权限 |
| plans/.prepare.lock、jobs/.release.lock | 运行时按原合同建 0600；共享目录就绪后，从锁内业务基线复核至交接结束持原两锁，保留 inode，不 unlink/重置 |
| 原计划/job/维护残件 | 不覆盖、清空或迁移成“成功”；未完结记录阻断正常安装 |
| /opt/sanq/deploy-state/installations/<安装身份>/（拟定） | root:0700，固定安装材料/阶段记录 0600；只记录交付摘要、前置观察、恢复实物与安装阶段，不成为应用 current/previous 权威 |
| 原 .env、.sanq-release-state.json、C4 marker | 原字节/owner/gid/mode及可恢复实物保存；工具安装保持原内容 |
| sanq-app_pgdata、/srv/sanq/uploads、sounds、备份根 | 核对实际身份和原权限；不复制替换数据库卷、迁移数据或重新布置挂载 |

安装材料要保存完整旧 17+Manifest、原归档（若尚无法取得则阻断正式恢复就绪）、九辅助件和三个外部文件的旧字节/元数据或原本不存在的事实、私有状态原件、容器完整 ID/image ID/声明/digest/挂载/原 restart 策略、实际 unit 状态与加载配置。旧源码 checkout、旧证据、快照和日常备份保留。安装记录中的观察值与旧 state 实物不取得第二份发布选择权。

## 3. 来源方案：复用 GitHub 精确对象，不新增发布权威

本合同选择“原已封存 17 归档 + 同准确 S 的固定源码对象 + 固定模板”作为最小输入，不先增设另一个发布 workflow、状态 seal、CA 或签名服务。

1. 复用 release_contract.verify_exact_candidate(S, S) 核同 S 的 seal、谱系、发布及最新准确 main CI，再复用历史 Runtime 归档校验核独立压缩摘要、17+Manifest和同 publish run/两 digest。manifest 的原 ciRunId另核其原始 main/push、准确 head及成功结果；不要把后续成功 CI 的新 ID 直接写入或等同原归档 ciRunId。既有历史归档函数本身未核最新 CI，不能单独作为全部来源门禁。包内 manifest 自报的 hash 不构成来源证明。
2. 九辅助件和未来 installer/Mac 工具逐项读取 S 的完整 Git commit/tree/blob：路径、普通文件类型、blob 身份、字节数、完整原文及 SHA256都核对；不能用 compare/files 的截断列表、可变分支名、工作区文件或 kit 内自报摘要代替。
3. 三永久 drop-in 是已审阅固定文本，必须与已验真 S 的 DROPINS 一致；不通过 import/exec 未验证目标 Python 来生成或验证文本。后续实现对模板的静态表达/一致性采用聚焦测试，不引入通用代码求值。
4. transport kit 可缓存原归档、固定源码字节和清单。清单绑定 S、原归档独立摘要、每项路径/大小/hash、格式版本与模板摘要，属于传输清点材料，不能自证可信、设置 readyToInstall 或授权 root 写入。根信任核对失败或原件不可得则阻断，不离线猜测通过。
5. 第一次 root 验证由操作者独立审阅、从可信准确 Git 对象核过的有限 bootstrap 实现；期望 hash 不能来自同一未验证 kit。bootstrap 仅标准库、固定路径和操作，不 import/exec staging 中目标文件；核验完成后复制到 root 私有位置、同步读回，再进入明确授权的安装阶段。
6. 日后应用发布不重新投递九工具；其完整性随已安装工具核对。工具低频升级另走同一准确交付路径，不能让正在运行的任务替换自身依赖。

此处是普通 GitHub 精确来源与文件权限合同，不恢复暂停的 C1 加载研究。它不声称抵抗恶意 root、跨克隆回退或没有外部证明的可信时间问题。

## 4. 安装顺序与中断边界

这是未来 installer 的固定顺序，不是本批已具备的命令。真正写入前须有明确授权、隔离验收及可审阅材料。

| 阶段 | 达到后才能继续 | 中断/未知结果 |
| --- | --- | --- |
| REVIEW_INPUTS | 精确来源/全清单/主机身份/旧 17/原配置与资源、系统 Python/依赖、units/挂载/备份/恢复实物齐全；无未完结 job/维护 | 只读阻断，不能声称已冻结 |
| PROVISION_AND_LOCK | 仅对原先不存在的固定私有目录显式建目录；随后持原 job/计划锁，重核业务基线、无 pending job及维护为空；既有 owner/mode/类型不符拒绝 | 只产生私有目录/原锁文件，不宣称维护生效，不清理或重置既有记录 |
| RECORD_INSTALL_INTENT | 独立安装记录及 maintenance/active.json 安装意图先同步读回；该 marker 与普通应用维护记录分 kind，不冒充 v1–v6 | 保留原件；普通 guard 拒绝不识别的 kind，startup 仍因非空维护目录拒绝 |
| LOAD_DENY_GATES | 三固定 drop-in 先用下述独立拒绝形态安装，daemon-reload后核有效加载属性和来源；仍不重启 daemon | 全部未确认前不改容器策略、不停业务、不覆盖 Runtime；此时不能声称跨重启已冻结 |
| FREEZE_SAVED_WRITERS | 持原两锁，先耐久保存完整三 ID/image/策略；仅对保存对象设 restart=no 并 stop，复核角色全集/DB/挂载/备份 | 只尽力处理保存 ID，无法确认则 FENCE_UNCONFIRMED；不推断新 ID 或自动恢复策略 |
| SNAPSHOT_MATERIALS_READY | 已停写/抑制重启的准确Lightsail手动快照available、原工具恢复材料及机外索引确认；不自动调用AWS；完整恢复演练延后 | 未核实材料不能覆盖受保护执行源；此阶段不声称restoreProven，不以实际恢复演练作为首版阻断条件 |
| WRITE_TOOLS | 在拒绝门禁和两锁下安装已验真九工具、正式 17+原 Manifest及元数据；按明确逐文件顺序同步/读回 | 保留安装意图、实际新旧字节和拒绝门禁，不继续执行混装工具或自动退回 |
| LOAD_PERMANENT_GATES | 全部新字节核对后把同三文件换为永久准确文本，daemon-reload并核 _installed_gate、API/签名/权限 | 旧加载拒绝形态与新非空目录 guard 都阻断冷启动；加载未知不清 marker |
| VERIFY_OLD_APPLICATION | 原 .env/state/C4 marker逐字不变；仅在前序已知成功后启动保存的原应用 ID，核实际 image/挂载/DB/HTTP/readiness，恢复准确原策略 | 启动可能写业务数据；失败停保存 ID 并保留真实证据，不据快照自动恢复旧盘 |
| COMPLETE_INSTALL | 全清单/有效 units/原应用/元数据读回、耐久安装完成记录；最后清理准确本次安装 marker并同步读回 | 完成记录或清理未知不重写/重放。marker可能仍在或已消失，按实际状态审阅 |

临时拒绝形态只占用上述同三个固定文件路径：

- docker.service：固定 [Service] 与 ExecStartPre=/usr/bin/false。
- sanq-backup.service：固定 [Service] 与 ExecStartPre=+/usr/bin/false。
- docker.socket：保持固定 ConditionPathExists=!/opt/sanq/deploy-state/maintenance/active.json，且安装 marker已耐久存在。

这些内容只用于一次性安装，正式 _installed_gate 必须拒绝它们。独立 bootstrap 核验它们已有效加载后才能进入 FREEZE。不以 drop-in 文件存在代替加载生效；不 stop/restart Docker 来充当停完写入者，不把 socket拒绝等同现役容器已停。永久 guard上线后仍在非空维护目录中拒绝启动，因此转换时不需要删除 marker制造窗口。

首版不重启或重建 DB/无关隧道、不迁移业务、不更新应用镜像。若真实源差异超出工具范围或旧应用无法在新工具下证明一致，停止并另审平台维护。/opt/sanq/runtime保持真实目录，17 与外部文件逐项变更不被描述为一个原子事务。安装期间不得从另一终端手工发布或更换工具。

## 5. 后续实现切片与退出条件

| 切片 | 必须交付 | 退出条件 |
| --- | --- | --- |
| D1：惰性材料与只读核验/计划 | 在拟定 install_minimal_executor.py 内固定清单、精确对象/原归档输入校验、无执行权的材料清点和安装差异；不接 host apply | 合法完整输入通过模型，错 source/hash/类型/链接/多缺成员/原件变更拒绝；不 import未验目标、不调用 Docker/systemd/AWS或写生产；实际 CI 通过 |
| D2：受限安装与失败保持 | 固定 root 读写目标、两锁、安装意图/临时门禁/旧工具实物保存、逐项同步与最终读回、明确人工恢复材料 | 故障注入覆盖每个耐久边界；未知不续跑、不自动重开，不写 DB；实际 CI 通过 |
| D3：Mac薄入口与一页 runbook | 固定 SSH 主机验证、准确子命令/参数、计划/SQL/回退摘要转交、重连 status/logs | 普通无迁移发布两次操作内；无任意 shell/URL/路径拼接，无新常驻设施；实际 CI 通过 |
| D4：统一真实隔离验收与生产材料 | 旧→新安装、Compose美元往返、系统Python/Prisma/Docker/PID1、SSH/SIGKILL/socket/daemon/reboot、连续双发布及工具失败保持 | 覆盖准确最终版本的安装/发布/冻结场景；快照和恢复材料可核对；完整VM恢复演练列交付后待办；通过后提交准确生产安装与main晋级材料 |

D1–D4是第三批内部切片，不新增项目目标。当前第一/二批源码及 CI 已推进，不把真实隔离验收记成完成。完成 D1/D2 不等于已获生产 root 写入授权；不会为每个模型测试要求生产主动演练。

## 6. 本批结束位置

本批只完成源码审计与交付/安装合同，未修改 build_bundle、publish workflow、17 清单、guard、备份清单、权限或生产文件；没有运行项目测试、installer或系统操作。文档中的临时拒绝门禁、安装 marker/记录和 kit 均为后续实现合同。

下一步实现 D1 惰性材料与只读核验/计划。真实安装、Mac入口、隔离验收、生产过渡仍 OPEN；满足最小执行器最终条件并恢复正常代码更新后，再返回三组暂停研究。
