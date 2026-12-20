# Runtime G5 — 正式 Mac 客户端与首次安装验收准入（2026-12-05）

> **2026-12-20 F10-B1 当前状态：F8_F9_FORMAL_INSTALL_FAILED / R1–R4_ORIGINAL_SERVICE_RESTORED / F10_A_MERGED_DEV_CI_VERIFIED / F10_B1_LOCAL_REVIEW / ROOT_CAUSE_UNRESOLVED / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO。** F8/F9 新 S、材料、现场准入后正式单次首装在 WRITER_FREEZE 拒绝，独立 StopPost 亦拒绝；无 Challenge / ACK / tool write / 完成 evidence，原失败 Attempt 禁止重交。旧 Runtime 18/18、9 helper absent；R1/R2/R3 技术恢复与 R4 顾客、Admin、POS 加载实测通过，非安装、G5 或 restore。F10-A [PR #3133](https://github.com/sanqin888/sanqinMVP/pull/3133) 最终 head `0b234bf63bb310ae6d177ff8bcfeed31f807a9a3`，[CI #7995](https://github.com/sanqin888/sanqinMVP/actions/runs/50600575327) SUCCESS，squash dev `4b5a37437e5fde240c2f023a816af9417f2a91f6`；独立 dev push [CI #7996](https://github.com/sanqin888/sanqinMVP/actions/runs/50606632403) SUCCESS（两次均 4 成功、6 按范围跳过）。 F10-A 只确认诊断缺口修复；F10-B1 隔离实验候选尚未远端交付或运行，仅 scoped synthetic，不是已定位根因或生产许可。须依据实际实验审阅，再决定后续证据驱动修复及独立晋级授权，不继承现场许可。保持旧 G5 准入合同、D4 deferred、restoreProven=false；详 [FI-MAC-1B9 §0T.11](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

> **2026-12-19 F9 历史状态：F7_FORMAL_INSTALL_FAILED / F7_TECHNICAL_SAFE_EXIT_COMPLETE / ORIGINAL_SERVICE_RESTORED / F8_MERGED_DEV_PR_CI_VERIFIED / F9_LOCAL_REVIEW / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO。** F8 PR #3130 最终 head `d49aff3d3df54c40892a36e70f2e515f78b0c3bf` / [CI #7987](https://github.com/sanqin888/sanqinMVP/actions/runs/50501532537) SUCCESS，dev `657dd3188a0ef29281f2fe42f071a0b5817ebb12`；独立 dev push #7988 初查 in_progress、交付前复核 SUCCESS（4 成功、6 按范围跳过），真实 Release 两解释器各1938、Mac264、Runtime1086、C1 412通过仅为离线证据。F7 真实首装未到冻结/工具写入/ACK/G5；实际安全退出、复业不等于首装或恢复成功。重新晋级必须先取得新 main 独立全 CI/双 seal、新 Kit/RID/Attempt、全 Host Preflight、新窗独立保护快照、业务/后台隔离（包括旧 App 启动和运行时清理/业务处理器，旧 Session/Drive 单轮许可不继承）、两个 exact grants、冻结后 Challenge/独立 AWS 见证与 Offhost ACK、同代完成及独立 evidence。不得以旧材料、旧 Attempt、先前快照/public readiness 或伪造成功替代。保持隔离另授真实 G5 prepare --save（digest pull、无网络只读 SQL inventory probe、私有 plan 持久化）、真实 plan ID 的 status/show-plan/logs/TTY；未 apply 的 RELEASE_INCOMPLETE/NO_RECORDED_MAINTENANCE 是合法观察，不 apply/rollback/migrate。新一轮成功后另批复业；异常保留原件且不重交；独立 D4 恢复仍 deferred、restoreProven=false。详 [FI-MAC-1B9 §0T.10](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

> **2026-12-19 F8 历史本地审阅状态：F7_FORMAL_INSTALL_FAILED / F7_TECHNICAL_SAFE_EXIT_COMPLETE / ORIGINAL_SERVICE_RESTORED / F8_LOCAL_REVIEW / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO。** F7 正式 S `de79704de81935fbf5d8c9505214cd34258ac4b0` 已单次提交，SAVED_WRITERS/ORIGINAL_RECORD 拒绝和 StopPost 拒绝，未到工具写入、冻结后快照、Offhost ACK 或 G5。已独立批准安全退出及原系统技术恢复，旧 Runtime 18/18、10新文件 absent、4/4原容器、32/32 retention 保持；旧 Attempt 已消费，不重交。F8 本地精确时间解析及前置只读合同回归未运行，必须以新精确 S/双 seal/新 Kit/RID/Attempt 按全部现场门禁执行成功后才单独授权真实 G5 plan、status/show-plan/logs/TTY 与独立复业；不得用旧原应用恢复、预保护快照、public readiness、伪造 plan 或 apply/rollback 代替。D4 deferred、restoreProven=false。详见 [FI-MAC-1B9 §0T.9](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

> **2026-12-18 F7 历史晋级前审计：F6_MERGED_DEV_CI_VERIFIED / F7_LOCAL_REVIEW / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO。** F6 PR #3127 / CI #7979 SUCCESS / dev `b9f6d2923e72ac97ea9b877c53785bdae507ee17`；时间模型通过，不证明完整真实首装或 G5。必须在新正式 S/双 seal/Kit/RID、全 Host Preflight、保护快照/权限/独立业务及后台控制、新单次 Attempt、冻结后独立见证/Offhost ACK 和同代完成证据全部实证后，保持业务控制，另获 plan 准备授权（digest pull、隔离 SQL inventory probe、私有 plan 持久化），使用真实 plan ID 固定 Mac 密码 sudo 的 status/show-plan/logs/TTY；未 apply 的 RELEASE_INCOMPLETE/NO_RECORDED_MAINTENANCE 是预期观察，不用 apply/rollback 或假 plan 凑验收。未通过/UNKNOWN 不恢复营业。D4 deferred、restoreProven=false；仅本地审阅、无首次安装/生产操作。详见 [FI-MAC-1B9 §0T.8](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

> **2026-12-18 F4 历史审计：F3_SCOPED_REAL_LAB_PASS_MERGED_DEV / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO。** F3 仅真实两合成服务 owned reload 原语，不证明本链。新 Runtime 首装成功路径恢复原应用/策略、清 marker；必须保持独立业务外围与后台写入控制，不能仅靠 Nginx 503 或 marker。真实 G5 分两段授权：密码 sudo 方案 B 使用 `sanq-deploy-manual.sh plan --target-sha <精确已封签 S>`（与非交互客户端共用解析器，但不授予 `sudo -n` 新权限），路由 `collect_deployment_plan.py prepare --save`，**并非纯只读**：核 main lineage、配对 seal、原应用、17 Runtime 文件 bytes 相等、迁移历史及容量/备份等，按 digest pull、无网络/只读 SQL inventory probe、私有 immutable plan 保存；不执行迁移、切换现役应用或 apply。目标仅使用受审正式 S（满足上述合同才可），不自动替换。保留其真实 plan ID；使用 Mac 固定 profile/密码 sudo 的 `sanq-deploy-manual.sh status <plan-id>`，并按已存在 CLI 核 show-plan/logs、TTY 恢复与独立原件。新候选尚未 apply 时 `RELEASE_INCOMPLETE`（原应用 current，目标未运行）、`NO_RECORDED_MAINTENANCE`、无新 apply unit、`canExecute=false`、`operationSuccessProven=false` 是预期业务观察；不要求 TARGET_RUNNING_OBSERVED，不伪造 plan/状态、不为实测 apply/rollback。身份/原件/路径/锁/异常未解释则 UNKNOWN/阻断；不提前开放生产。新 G5 及恢复营业均待授权；详见 [FI-MAC-1B9 §0T.5](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

> **2026-12-12 历史决议（仍约束验证时序）：R5_C1_SCOPED_PASS / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_FORMAL_E2E_DEFERRED_TO_PRODUCTION_WINDOW_NOT_RUN / PRODUCTION_NO-GO。** 用户明确批准取消本轮完整 Lab 首装前置，改为生产非营业维护窗内完整首装及 G5，接受相应风险。R5-A/B 已合并 dev@a010adb3；真实 Lab run/cleanup 初始 Context 已验，但不等于正式首装或 G5。必须先建立可验证的独立业务/外部写入控制（原 installer 成功会恢复应用/策略并清 marker），确认真实 plan 的独立 prepare --save 权限与目标，安装后真实 Mac status/show-plan/logs，不为验收 apply/rollback；未完成不得恢复营业或正常发布。失败/UNKNOWN 保留控制并审事故处置。新正式材料、快照、权限、一次提交/恢复审批及 D4 deferred/restoreProven=false 不变。详见 [FI-MAC-1B9 §0N](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0n-2026-12-12-utc--r5-c1-验收与-r5-d-生产首用决议)。以下旧记录保留历史语境，不是当前门禁。

> **历史状态（2026-12-07）：D3A_SOURCE_CI_VERIFIED / D3B_FIELD_PLAN_LOCAL_REVIEW / G5_FORMAL_STATUS_E2E_BLOCKED / PRODUCTION_SUDO_CUTOVER_NO-GO。** PR #3097 / CI #7899 SUCCESS / dev@04cff183；独立人工首次安装 CLI 已通过源码 CI；2026-12-07 Mac 真机固定解释器/隔离加载与 help 已获操作者成功回执（B0 PASS），未真实安装或 SSH。2026-12-07 用户明确批准方案 B，正式 G5 plan/status 移至生产首次安装后、恢复营业/正常发布前同一维护窗口；此前置顺序历史记录不再为强制先建完整非生产环境的依据。现有 installer 会启动原应用、恢复策略、清 marker，故必须先核实独立营业/外部写入控制及真实 plan 准备（不为验收执行 apply），不能假定原冻结持续。首装前源/身份/权限/备份/快照/恢复准备与独立现场授权不变，完整 D4 隔离/恢复实演仍 DEFERRED。参见 [D3-B §0G](Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。以下历史记录不代表现场已验收。
>
> 本文记录**已经得到的事实、尚缺少的生产前证据和明确不可放宽的门禁**，不等同生产首次安装许可。与 [G4 已验原生 SSH/TTY](Runtime-G4-Mac-SSH-TTY-acceptance-20261205.md) 及 [安装合同](../architecture/Runtime最小执行器工具交付与安装合同.md) 一起使用。

## 1. 正式客户端与实验机现状

```text
Mac sanq-deploy-manual.sh (Python 3.14.10)
  → sanq_deploy_manual.py / pinned ~/.sanq-deploy profile
  → /usr/bin/ssh -F /dev/null -tt (strict hostkey, single identity)
  → remote sudo -k -p (interactive password; no sudo -S)
  → installed /opt/sanq/runtime/ops/release/release_task.py status <real-plan-id>
  → original deployment plan / locks / maintenance marker / systemd observation
```

- 2026-12-05 Mac `sanq-deploy.sh local-check` RC0、人工 `--help` RC0，**都没有实际发起远端 G5 请求**。
- Mac 现有 `ad8d7a18` 比 `origin/dev@50d11171` 少 4 个提交；GitHub 对比该四提交仅文档与 G3 离线模型测试，**没有修改 `sanq_deploy_manual.py` 或依赖的 `sanq_deploy.py`**。
- `SanQ-G3-LAB-20261205` 的现场回执明确 `RUNTIME_RELEASE_TASK_ABSENT`，未发现可核真实 `<plan-id>`、正式安装来源、root 私有状态或完整业务依赖。不可用一个假任务 JSON/临时 root helper 模拟通过。
- `status` 是**发布业务层面观察**，依原 `.release.lock` / `.prepare.lock` 协议读取（源码在锁不存在时可用 `O_CREAT` 创建锁文件），不表示绝对无文件系统写入；`canExecute=false`、`TARGET_RUNNING_OBSERVED` 或 SSH RC0 **不等于发布/安装成功证明**。
- **结论：正式人工客户端 E2E 未执行；当前 G5 BLOCKED。** 11 月 22 日原生 `ssh -tt`/sudo/TTY 历史 PASS 不能当作正式客户端 PASS。

## 2. 首次安装客户端相关接口：按当前开发状态区分

| 接口 | 来源与作用 | 当前状态 |
| --- | --- | --- |
| `sanq-install.sh status --source-sha … --retention-id …` | 既有 Mac 公开只读 `systemctl show sanq-runtime-install-<retention>.service`，不提供持久成功证明 | 已有源码；真机未验 |
| `sanq-install.sh check-target …` | 固定本机目标 JSON 的结构/hostkey 校验，不认证 AWS 来源 | 已有源码；生产准入 NO-GO |
| `sanq-install.sh evidence …` | 本批 **FI-MAC-1B3c 本地新增**：固定 SSH 调用现有 VM `installation-evidence-query`，只收校验过的 canonical 摘要，要求全部执行/安装完成/恢复授权字段 false | **本地代码与测试已写，尚未 CI，未合并/安装** |
| `sanq_install_live.py::open_live` | 私有实时 SSH 三帧原语：目标请求、人工 AWS 快照证据、Mac 离机 fsync 索引 ACK | 已有私有代码；**没有公开 submit CLI**，不得直接对生产调用 |
| `install_minimal_executor.py installation-evidence-query` | 原 VM installer owner 的受限 root 两锁原件查询；返回原件结构核验，而非历史成功证书 | 已有代码；生产未安装；无已审精确 sudoers allowlist |

注意：目前 ubuntu 方案 B 是**密码 sudo**。新增 `evidence` 的非交互 `sudo -n` 在没有经单独审阅的准确 `source-sha/retention-id` 允许规则时将拒绝。**不得以全量 NOPASSWD、任意 sudo 路径、生产授权或自动安装绕过**。公开提交路径仍缺少可审的人工 AWS 凭据/快照来源验证、离机保存原件/一次性交易/失败未知状态审查。

## 3. 独立安全边界与失败语义

- **单一权威：** VM `ops/release` 的固定安装合同、可信源码 archive/Manifest、九 helper、原双锁和 root 私有记录。不可在 Mac 创建第二份任务成功权威。
- **受限 root 证据：** VM 的结构观察可核维护 marker 当前缺席、同代次原件及 manager 当下状态；预清 marker 的 `completion.json` 与 manager unit 已回收均**无法证明历史 clean exit**，`managerHistoricalCleanExitProven=false`、`installationComplete=false`、`restoreProven=false`。如需要后清标记持久证书，需要单独设计持久合同与故障窗口。
- **硬故障：** SSH 失败/中断、超时、非 canonical 数据、源或身份不符、lock 不可取、目录/原件缺损、未知 plan、已改变目标、来源不可信 → BLOCKED/UNKNOWN；绝不重交 `installation-submit`、自动清 marker、擅自启动服务或推断成功。
- **现场权限：** 用户批准了接口源码扩展，**没有批准**生产 sudoers、部署、快照创建、真实安装、AWS 网络修改或未知结果自动恢复。

## 4. 剩余任务与执行顺序

1. **FI-MAC-1B3c 本批交付：** 本地新公开 `evidence` 固定查询与负向测试；待 PR GitHub CI 才有源码验证，不得称已完成实机。
2. **FI-MAC live peer 接口扩展（后续本地批次）：** 独立审阅原 `sanq_install_frames/evidence/offhost/live` 一次性交互、人工 AWS 真来源核验、Mac 离机耐久 ACK、凭证及退出清理；在用户明确授权的安全边界内实现，**在生产源/快照/权限/终态门禁没有明确验收前不开放生产提交**。
3. **准确定义权限与上线时序：** 受限 VM `installation-evidence-query` 的 sudoers 精确白名单、source/runtime ownership、撤销路径需另外审阅；生产 sudo 方案和首装 bootstrap 先后次序未闭环，不能擅自把 G5 真实端到端从生产前门禁移动到安装后。
4. **G5 真正运行：** 仅在具有完整受审 Runtime 安装、真实已有 plan ID、可信 SSH/hostkey/原件及业务依赖的目标机上，实测 `sanq-deploy-manual.sh status`；分别证明交互 sudo、结果解析、失败后 Mac TTY 恢复。允许结构化 UNKNOWN，不伪称健康或发布成功。

可选方案：若坚持**生产首次安装前**完成 G5 全端到端，需另行建设完整真实依赖的非生产安装环境；不能在当前空 Ubuntu 实验机复制一两个脚本凑数。若需要改变原架构/长期授权或发布门禁，须先说明成本、影响及替代方案并获得新的明确批准。

## 5. 阶段结论

**G4 原生 SSH 历史 PASS；G5 静态调用链已审、实机 E2E 尚未执行；FI-MAC 只读 evidence 本地实现待 CI；首次安装 public submit 与可信历史终态仍 OPEN；生产 sudo 切换及 Runtime 首次安装继续 NO-GO。** 任何文档或 PR 合并都不代表实际 AWS/生产执行成功。
