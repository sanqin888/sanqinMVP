# Current 12-context dependency graph

## 2026-12-31 — R4-P4-C 最终候选入口（本地待审）

基线 `bb4b972def098442911080d6420d25cd013da9a5`（PR #3143 已合并）。静态边界：Runtime/Ops 外层 `sanq_outer_launch` → 已 pin 的 `sanq_outer_session_cli` → 现有 bound_entry/authority/signatures/public_exchange、history/timer_exit、原 sanq_deploy transport；history → perimeter，timer_exit → foundation，foundation 延迟复用 history，无新增业务 context/公开 API、第三方依赖、固定成员或 scanner 例外；12-context 计数 CI 待验。 `feat/runtime-r4-p4c-final-entry` 本地源码/测试/差异审阅，CI PENDING；真实 SSH/sudo、Mac/VM 信任配置、端到端时间预算及现场组合 NOT RUN。保留 LIVE_MUTATION_ENABLED=False、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、restoreProven=false、PRODUCTION NO-GO；未提交远端，未执行生产操作。详 [R4-P4-C 最终入口与现场验收合同](../runbooks/Runtime-R4-P4C-最终入口与现场验收.md)。


## 2026-12-27 UTC — R4-P4-C 私有 R3 foundation（本地待审）

既有 Runtime/Ops 内 `sanq_outer_live_foundation` → perimeter/protection_binding/live_probe，延迟复用同 source 的 install_minimal_executor 只读 helper；live_mutations/bound_entry → foundation，无反向 import 或新增 context 边/SCC、公开 API、外部依赖、固定交付成员或例外。按静态审阅 12-context 图/计数不变，CI/scanner 待。[R4-P4-C 实况保护合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-C 私有候选入口（已合并 dev / CI #8017 SUCCESS）

既有 Runtime/Ops 内 `sanq_outer_protection_binding` → perimeter/authority/identity/clover_generation；`sanq_outer_public_exchange` → perimeter/authority/tagged_http；live_mutations → 上述二者；`sanq_outer_bound_entry` 组装现有模块，原 verifier 共享精确签名校验。无反向 import/业务 context 边/SCC、公开 API、第三方依赖、固定交付成员或基线例外；静态审阅 12-context 图及计数不变，CI/scanner 待。[R4-P4-C 候选集成合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-B 私有外围证据模块（已合并 dev / CI #8015 SUCCESS）

既有 Runtime/Ops 内 `sanq_outer_nginx_drain` → live_probe/perimeter；`sanq_outer_tagged_http` → perimeter；live_mutations → 两模块。无反向 import、业务 context 边/SCC、公开 API、第三方依赖、固定交付成员或基线例外；静态审阅 12-context 图/计数不变；PR #3141 CI #8015 SUCCESS，已合并 dev。[R4-P4-B 证据与接口合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P4-A 私有 Clover 代际交接（已合并 dev / CI #8012 SUCCESS）

既有 Runtime/Ops owner 内 `sanq_outer_live_identity` 提供原 ContainerPin/LivePins/原代解析（原 probe 重新导出）；`sanq_outer_clover_generation` 依赖 identity、authority、perimeter；probe 与 mutations 依赖 generation，identity 无反向导入。无新的业务 context 边/SCC、公开 API、外部依赖、交付成员或基线例外；按静态审阅 12-context 图及计数不变；PR #3140 CI #8012 SUCCESS 并合并 dev。[R4-P4-A 交接合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。

## 2026-12-27 UTC — R4-P3-D8 原语实测与私有校验收紧（本地待审）

只调整 Runtime/Ops 既有私有状态机及 lab verifier 和对应测试，不增加直接 import、跨 context 边/SCC、公开 API、外部依赖、交付成员或基线例外；按源码审阅依赖图与基线计数不变，实际 CI/scanner 尚未运行。[D8 实验原始证据及边界](../runbooks/Runtime-R4-P3C-真实原语独立验证计划-20261226.md)。

## 2026-12-26 UTC — Runtime R4-P3-C 离线证据核对（本地待审）

新增私有 `ops/release/sanq_outer_lab_verifier.py`，仅单向导入同 Runtime/Ops owner 的 `sanq_outer_perimeter` 与 `sanq_outer_live_probe.ContainerPin`，没有新的业务 context import、schema、公开 API、部署入口、外部依赖或 Kit 成员；12-context 依赖边/SCC/基线计数按源代码边界不变，实际 scanner 和测试尚未运行。验证结果永不授权安装或修改生产。

## 2026-12-26 UTC — Runtime R4-P3-B 授权与受控写入接口（已合并 dev / CI #8006 SUCCESS）

P3-B 在同 Runtime/Ops owner 新增私有三模块：`sanq_outer_live_authority` → `sanq_outer_perimeter`；`sanq_outer_live_signatures` → `sanq_outer_perimeter`；`sanq_outer_live_mutations` → `sanq_outer_live_authority` / `sanq_outer_live_probe` / `sanq_outer_perimeter`。不导入应用业务 context、Prisma、正式 installer 或 Mac transport；不新增 12-context 依赖边/SCC、外部依赖、公共 API、Kit成员或基线例外（架构 scanner 尚未运行），无数据库迁移。生产写入仍硬拒绝，不提升边界权限。

## 2026-12-26 — Runtime R4-P3-A Live Host 只读取证

新 `ops/release/sanq_outer_live_probe.py` 只依赖 Python 标准库与同 owner 的 `sanq_outer_perimeter.py` 类型，不导入业务/Prisma、正式安装器或 Mac 传输接口。Runtime/Ops 单向依赖未新增业务 context、跨上下文导入、SCC、公共 API 或运行时 Kit 成员。未运行架构 scanner，**不声称计算验证已通过**；NO MIGRATION REQUIRED / PRODUCTION NO-GO。

## 2026-12-26 UTC — Runtime R4-P2 独立外围组件（本地待审）

新 ops/release/sanq_outer_perimeter.py 是 Runtime/Ops 私有同所有者模块，仅依赖 Python 标准库，不导入正式安装器、业务 context 或数据库，也不反向引入正式 install/Runtime/Kit 路径。12-context 依赖边、SCC、基线债务、既有接口与构建成员均未改变（尚未运行架构 scanner、Release 测试或 CI）；无迁移。其授权/恢复边界及未完成的 Host adapter 见 [R4-P2 合同](../runbooks/Runtime-R4-外围隔离与独立安全退出-20261226.md)。


## 2026-12-20 UTC — Runtime R6-E5-F10-B2 Docker stop 回执修复（本地待审）

F10-B1 PR #3134 的标准 CI #7997 SUCCESS 及三组真实 lab FAILURE 已核，明确复现既有 Runtime/Ops bootstrap owner 私有 CLI 回执拒绝。F10-B2 仅改变固定 stop 选项及离线回归，不扩大既有调用者、权限、成员、公共/持久合同、业务上下文依赖边/SCC 或基线；独立 lab 与标准 CI 不改。不动另属运行时日常维护的 maintenance_guard。仅本地差异审阅，未运行 scanner/CI，NO MIGRATION REQUIRED。详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-20 UTC — Runtime R6-E5-F10-B1 隔离冻结复现实验（历史本地候选；实际远端结果见上节）

F10-A [PR #3133](https://github.com/sanqin888/sanqinMVP/pull/3133) 最终 head `0b234bf63bb310ae6d177ff8bcfeed31f807a9a3`，[CI #7995](https://github.com/sanqin888/sanqinMVP/actions/runs/50600575327) SUCCESS，squash dev `4b5a37437e5fde240c2f023a816af9417f2a91f6`；独立 dev push [CI #7996](https://github.com/sanqin888/sanqinMVP/actions/runs/50606632403) SUCCESS（两次均 4 成功、6 按范围跳过）。 F10-B1 仅 Runtime/Ops 所属独立实验与离线 guard；生产实现与交付成员不变，未新增业务上下文依赖边/SCC、公共/持久合同或基线债务，标准 CI 不变，实验利用既有 owner 私有原语作为测试目标，不作为生产调用路径。未运行架构 scanner 或 CI；NO MIGRATION REQUIRED。详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-20 UTC — Runtime R6-E5-F10-A 冻结事故复盘与诊断修复（已合并 dev）

F10-A 同既有 Runtime/Ops owner 的 bootstrap installer 私有诊断改动与离线回归，未修改 App/业务模块、Prisma、迁移、CI workflow、依赖清单、公共 API、Runtime 17成员/Kit成员或权限边界；未新增依赖边/SCC。旧 API 停止观察（exit137，daemon SIGTERM 30s 后强制退出）与 Runtime 合同拒绝须独立分析，未因此修改 App graceful-shutdown 生命周期。R1–R4 独立恢复原业务；G5 和 D4 未验。未运行架构 scanner。NO MIGRATION REQUIRED；详 [FI-MAC-1B9 §0T.11](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0t11-f10)。

## 2026-12-19 UTC — Runtime R6-E5-F9 正式首装材料重新晋级前收口审查（本地待审）

F8 [PR #3130](https://github.com/sanqin888/sanqinMVP/pull/3130) 最终 head `d49aff3d3df54c40892a36e70f2e515f78b0c3bf`，[CI #7987](https://github.com/sanqin888/sanqinMVP/actions/runs/50501532537) SUCCESS（4 成功、6 按范围跳过），squash dev `657dd3188a0ef29281f2fe42f071a0b5817ebb12`；head 与 squash 的 21 文件补丁一致。实际 ops 日志：Release 默认解释器 1938 项 / 619.878s，真实 CPython3.10.22 1938 项 / 846.400s，Mac CPython3.14.10 Linux 离线 264 项、Runtime 1086 项、C1 CPython3.12.15 412 项均 OK；默认解释器精确补丁版本未打印。独立 dev push [CI #7988](https://github.com/sanqin888/sanqinMVP/actions/runs/50505549575) 初审运行中，远端交付前复核已 SUCCESS（4 成功、6 按范围跳过）；晋级前仍须重新核最新 dev 精确 CI，不得以 PR CI 替代。

F9 仅文档收口：main/dev 共基、F8 精确差异及固定的 17 Runtime 两许可成员差异复核，无新的生产源代码、依赖边、SCC、业务 context、schema、migration、清单或 CI workflow 修改；未运行架构 scanner。既有 Runtime/Ops owner 与独立 Mac/VM/CloudShell 权威不变。对旧 App `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8` 实际源码的启动/定时处理器（DataRetention、Orders、Clover、Uber、Accounting）审阅仅形成现场独立业务及后台隔离准入要求；没有修改业务边、DB、配置或扩展权限。F8 CI 不授予生产或 G5 执行权，详 [FI-MAC-1B9 §0T.10](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。NO MIGRATION REQUIRED。

F8_MERGED_DEV_PR_CI_VERIFIED / F9_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab 前置豁免非 PASS，G5_FORMAL_E2E_NOT_RUN，D4 deferred，restoreProven=false。

## 2026-12-19 UTC — Runtime R6-E5-F7 现场失败及安全退出 / F8 时间精度修复（历史本地审阅；实际远端核验见上节）

F7 正式首装现场 SAVED_WRITERS/ORIGINAL_RECORD 阻断及 StopPost 拒绝，后独立技术安全退出/原业务恢复，旧 Runtime/App 保持；非 G5/恢复验收。F8 同一 Runtime/Ops owner：`install_minimal_executor.py` 单一 Docker 原行合同同时供只读 baseline 与 saved writer 原件验证，精确纳秒代际比较，依赖既有 `release_contract.py`（普通微秒时间）及 `deployment_plan.py` 现有导入。Mac 独立 `sanq_install_frames.py` 纯微秒 helper 供既有 evidence/result 消费，保持独立分发，不引入 VM runtime 执行器到 Mac。业务 12-context、依赖方向、SCC/架构基线、数据库 schema、持久字段、CLI、权限、协议、CI workflow、五 bootstrap/17+Manifest/9 helper/3 drop-in/32 kit 不变；仅现有许可的 release_contract Runtime 成员变化，未新增 ALLOWED_CHANGES。未运行 scanner/CI，NO MIGRATION REQUIRED。F8_LOCAL_REVIEW / PRODUCTION_NO-GO；G5_NOT_RUN、D4 deferred、restoreProven=false，完整 Lab WAIVED 非 PASS。详 [FI-MAC-1B9 §0T.9](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-18 UTC — Runtime R6-E5-F7 正式首装材料晋级前收口审查（历史审阅；正式实测见上节）

F6 [PR #3127](https://github.com/sanqin888/sanqinMVP/pull/3127) 最终 head `ffccd7aee24758064ecc39fbedc13c247f54b53a` / [CI #7979](https://github.com/sanqin888/sanqinMVP/actions/runs/50377340772) SUCCESS（4 成功、6 按范围跳过），squash dev `b9f6d2923e72ac97ea9b877c53785bdae507ee17`。实际日志 Release 默认 Python 与 CPython3.10.22 各1928 tests OK，Mac3.14.10 262、Runtime1086、C1 3.12.15 412 tests OK；非现场容量验收。 F7 仅文档审计，既有 Runtime/Ops owner、单一来源/原件/任务状态权威、12-context 依赖方向、SCC、现有架构基线不变（未运行 scanner）。核 main/dev 分叉及固定五 bootstrap、17+Manifest、9 helper、3 drop-in、32 kit，旧来源→dev 仅允许的 deploy_release.py/release_contract.py 两 Git blob 变化，非正式新 archive 或现场证据。F6 stage 限额与独立 containment/StopPost 不新增权限/依赖；没有改变业务模块职责、schema、持久协议、CLI 或 CI。后续独立正式 main 全量 CI/双 seal、精确新材料与全部现场门禁 [FI-MAC-1B9 §0T.8](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。F7_LOCAL_REVIEW / PROMOTION_AUTH_PENDING / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab WAIVED 非 PASS，G5_FORMAL_E2E_NOT_RUN、D4 deferred、restoreProven=false。 NO MIGRATION REQUIRED；本地分支未提交/推送。

## 2026-12-18 UTC — Runtime R6-E5-F6 有界阶段预算一致性修复（历史本地审阅，已合并 dev，见上节）

F5 [PR #3126](https://github.com/sanqin888/sanqinMVP/pull/3126) head `735f8a42d183570d4e4022a7e8de0b47f885d41c` / [CI #7977](https://github.com/sanqin888/sanqinMVP/actions/runs/50362504365) SUCCESS（4 成功、6 按范围跳过；Mac 3.14.10、Release 默认及 3.10、Runtime、C1 离线均成功），squash dev `2936eaa1085cbd6465fcbe25b341adf2daf2ce58`。 用户批准 F6 方案 A：正式初段600s、独立只读预检300s不变；工具阶段固定900s（含目录、初末及外层复核），每项最多300s且不超过阶段余量。正常任务入口共享7200s上限，manager 子预算最多30s，源读取/主机命令/正常持久化边界与阶段统一，阶段切换拒绝迟到结果；两次人工等待各1800s上限并受总余量约束，完成阶段及最终身份检查不接受逾期成功。原 systemd Start7200/StopPost900、Mac client10000、人工批准窗口、全部复核、独立 containment/StopPost 与一次性授权不变。正常阶段受限 journal `SANQ_INSTALL_BUDGET` 固定标签/elapsedMs/remainingMs，工具9/18/27进度，仅诊断。已开始的同步文件系统调用可能延迟完成；不当作撤销，保留部分/未知原件并拒绝下一正常操作，不自动重试。 同一 Runtime/Ops installer owner 内使用 Python 标准 ContextVar 限定正常写入，复用现有 release_contract 与 journal，依赖方向、12-context 基线及交付集合保持。 本地分支 `fix/runtime-r6-f6-stage-deadlines`；容量模型非实测，新增近边界、单项与总预算、晚复核、completion、独立清理与定长诊断的离线回归，未运行本地 lint/build/test 或 CI。无新依赖、跨上下文边、SCC、业务 schema、CLI、持久原件字段、权限、协议、CI workflow 或交付成员；NO MIGRATION REQUIRED。F6_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab WAIVED 非 PASS，G5/D4/restore 未验证，历史 Attempt 不复用。详见 [FI-MAC-1B9 §0T.7](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-18 UTC — Runtime R6-E5-F5 容量模型（已合并 dev，历史记录）

F4 已完成 [PR #3125](https://github.com/sanqin888/sanqinMVP/pull/3125) / [CI #7975](https://github.com/sanqin888/sanqinMVP/actions/runs/50356309528) SUCCESS（1 scope 成功、9 纯文档按范围跳过），squash dev `88e64096a7b7d17098c1ba9a80990c5fcfa348bd`。 F5 仅在同 Runtime/Ops owner 的既有 manual complete fixture 添加三项模型测试，不改变生产代码、依赖方向、跨 context 边、SCC、依赖包、schema、CLI、协议、持久原件、权限、deadline、CI workflow 或固定交付集合。源码容量与边界审查及需独立批准的候选修复详见 [FI-MAC-1B9 §0T.6](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。未运行 scanner/CI，PRODUCTION-NO-GO。

## 2026-12-18 UTC — Runtime R6-E5-F4 源码链与现场门禁审阅

F3 已完成 [PR #3124](https://github.com/sanqin888/sanqinMVP/pull/3124) / [CI #7973](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102166) 10/10 SUCCESS / [real-systemd lab](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102376) job 155311001858 SUCCESS，dev `96e382f3ff9cf7559fb8c3ca4422a1e165b0ab94`；精确 Jammy 249.11-0ubuntu3.23/Python3.10.12 两合成服务真实 reset、同代静态投影、实际 deny gate 与 argv drift 负例 PASS。仅 scoped 原语，不证明生产唯一根因/全四单元/全首装/G5/恢复。 F4 仅中文文档审阅，安装器/旧业务/日常发布 owner 不变；7次 pre-freeze 完整复核、独立后置预算、真实 G5 及原应用自启动后台写入均沿既有边界，未引入新模块、跨上下文依赖、SCC、包/schema、持久字段、协议、CLI、sudoers、CI 或固定交付集合。不把风险处置/材料审阅提升为执行授权；下一轮现场门禁见 [FI-MAC-1B9 §0T.5](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。本批 scanner/CI 未运行、生产 NO-GO。

## 2026-12-18 UTC — Runtime R6-E5-F1/F2 已合并、F3 历史隔离实验候选

F1 已合并 dev f324a05b（CI #7969 SUCCESS）：首装 installer 内存内精确比较 owned reload 的 ExecStart 静态内容与清零历史；F2 在同一 StopPost owner 复用既有原件/来源/manager/两锁复核及 journal，部分库存只读分类仍非零，不增加清理权限。静态审阅无新模块、跨上下文依赖、SCC、依赖包、业务 schema、持久原件格式、CLI、sudoers、Mac/VM 协议、交付成员或兼容路径；F2 PR #3123 / CI #7971 SUCCESS / dev 36aec92b；F3 从该基线仅新增工程实验脚本/测试及独立 hosted workflow，依赖方向为实验 → 现有 Runtime/Ops owner（仅调用比较与证据解析原语），不由生产 owner 反向加载或进入固定交付清单，无新增业务 context、SCC 或运行依赖。F3 scanner/CI 及真实实验未运行，生产 NO-GO。详见 [FI-MAC-1B9 §0T](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-17 UTC — Runtime R6-I 同 owner 来源观察性能

release_contract.py 复用现有 Runtime/Ops 来源 owner 的精确 Git Blob 内存缓存及 per-request deadline；install_minimal_executor.py、release_task.py、maintenance_guard.py 沿既有 import/fetch port 使用。无新生产模块、跨上下文依赖、SCC、schema、历史原件字段、权限或固定交付成员；独立 Recovery/StopPost 保持原边界，交互式预检 stderr 非协议。R6-H6-3 CLOSED、R6-H6-4 deadline blocked，R6-I 用户已授权本地实施；scanner/CI 未运行，生产 NO-GO。详见 [FI-MAC-1B9 §0S](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-14 UTC — Runtime R6-H 同 owner 历史迁移兼容合同

在现有 release_contract.py owner 固定两组精确历史迁移身份及只读 Git blob 证明；首装 install_minimal_executor.py 与日常 deployment_plan.py / collect_deployment_plan.py 复用既有 release_contract import，无新模块、跨上下文导入、依赖包、业务 schema、SCC、权限、CLI、持久原件字段、交付成员或 Mac/VM 协议。maintenance_guard/release_task/Recovery 保持原计划/原历史摘要与授权门禁，兼容只在已验证的迁移身份判断，不归一化事实。R6-G3 CLOSED / R6-G4 MIGRATIONS BLOCKED，用户授权 R6-H 本地候选；scanner/CI 未运行，生产 NO-GO。详见 [FI-MAC-1B9 §0R](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-14 UTC — Runtime R6-F Systemd 249 同 owner 修复

Runtime/Ops 原 install_minimal_executor.py 内共用 R5-A typed-empty 证明规则和 Host 属性解析；固定两服务三 Hook 的窄 D-Bus 查询，Recovery v1 原始 commands 同步采集与离线校验，不增加 schema 字段、交付成员、CLI、sudoers、Mac/VM 协议、依赖包、跨上下文导入、owner、SCC 或兼容迁移路径。原 R6-D2 CLOSED、D3 SYSTEMD BLOCKED，历史原件保留；真实 Host 6/6 typed proof 只读取证通过，扩展历史兼容修复调用链静态审阅无依赖图变化。测试已编写但未执行，scanner/CI 未运行；生产 NO-GO。[FI-MAC-1B9 §0Q](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-14 UTC — Runtime R6-A MERGED / R6-B/C 本地候选

R6-A #3113 CI #7941 SUCCESS、dev@1ecb4dbc。R6-B/C 仍为 Runtime/Ops 既有安装器 owner，新增直接 root 只读诊断入口（用户批准）、复用既有内部观察和内存采集；无新增业务上下文、跨上下文导入、依赖包、SCC、schema、固定交付成员、sudoers、Mac/VM 帧或持久合同；未改变 12-context 基线及兼容债务。R6-B/C scanner/CI 未运行，不授予生产执行许可。详见 [FI-MAC-1B9 §0P](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。

## 2026-12-12 UTC — R5-C1 验收及 R5-D 用户决议（本地待审）

R5-A/B 已合并（#3109/#3110，CI #7931/#7933 SUCCESS），真实 Lab 初始 run/cleanup manager context、空材料拒绝、Journal 接收 scoped PASS。用户批准完整 Lab 首装前置 WAIVED、G5 移至生产首装后恢复营业前；未改变任何源码、owner/导入边/SCC、12-context 基线、兼容路径、固定交付/权限/持久协议或 CI。仅验证地点/顺序调整，不重开 D4、C1/CPython/R2，不标 restoreProven。独立业务控制及新正式材料/现场审批仍阻断生产。scanner/本批 CI 未运行。详见 [FI-MAC-1B9 §0N](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0n-2026-12-12-utc--r5-c1-验收与-r5-d-生产首用决议)。

## 2026-12-12 UTC — R5-B safe stage diagnostics（历史实施记录，已合并，最新见上节）

R5-A PR #3109，CI #7931（48933696715）SUCCESS，squash 合并 dev@8cf26bac282814c587df58a22164d62db9c93979；仅离线 CI，不是实际 systemd 249 活任务证明。 Runtime/Ops 同 owner 仅新增标准库 contextvars/socket 与现有 Systemd Journal 非权威本地诊断出口，无新增业务/跨上下文导入边、owner、SCC、权限、依赖包、数据库、固定交付集合、Mac/VM 帧或持久事务合同。无新兼容迁移路径；R5-B scanner/CI 未运行，生产 NO-GO。详见 [0M](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0m-2026-12-12-utc--r5-b-safe-stage-diagnostics)。

## 2026-12-12 UTC — R5-A Systemd typed empty properties（已合并 dev）

Runtime/Ops 同 owner 内修复固定 host observation；增加既有 Systemd 自带 busctl 的精确只读 argv 白名单与缺失空数组核验，不新增权限、业务 owner、跨上下文导入/SCC、架构基线、依赖包、持久/外部协议或17+Manifest/九helper/五bootstrap/三dropin集合。Bootstrap 源码字节改变，需新 S。属于内部原子修复，无临时双读迁移路径或兼容登记变动。R5-A CI #7931 SUCCESS、PR #3109 已合并；未执行真实活任务。R4 失败已安全退出，生产 NO-GO。详见 [0L](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0l-2026-12-12-utc--r5-a-systemd-typed-empty-properties)。

## 2026-12-10 UTC — FI-MAC TTY Compatibility（本地待审）

Runtime/Ops 同 owner 内人工 TTY adapter 改用 Python 标准库已有 SelectSelector，既有 SSH pipe selector 不变；无新增跨上下文导入边、owner/SCC、架构基线、依赖包、持久/外部协议或17+Manifest/九helper/五bootstrap/三dropin集合变化。两项离线 PTY 回归；未运行 scanner/CI，生产首装 NO-GO，原入口已恢复。详见 [0K](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0k-2026-12-10-utc--fi-mac-tty-compatibility)。

## 2026-12-10 UTC — Unified GitHub API Authentication & Rate-Limit Readiness（本地待审）

Runtime/Ops 同 owner 内 release_contract.py 统一固定 VM root 私有只读 PAT 与 core quota 预检，既有 release consumers 复用该 owner；无新跨上下文 import、owner/SCC、业务基线、第三方依赖、数据库、17+Manifest/九helper/五bootstrap/三dropin集合变化。新增独立 host 私有配置及 root 只读诊断，不增加 sudoers/manager 属性或持久事务 schema，不将凭据纳入恢复包；整机快照仍包含它。未运行 scanner/CI/现场，生产 NO-GO。详见 [0J](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0j-2026-12-10-utc--fi-github-api-readiness)。

## 2026-12-09 — FI-Systemd Compatibility（本地待审）

Runtime/Ops 同 owner 内两处历史只读解析修复；无新导入边、依赖包、业务 owner、SCC、架构基线或17+Manifest/九helper/五bootstrap/三dropin集合变化（bootstrap源码字节改变，需新S）。活动 manager 校验和外部/持久化协议不变，不建立双读/回退路径。未运行 scanner/CI；生产 NO-GO。

## 2026-12-08 — Runtime B1-S3 / S4-2 现场验收文档同步

仅更新正式 main 封存、Mac 惰性安装材料、生产 sudo/cloud-init 只读审计、私有候选/回退包与维护窗口交接。未修改任何源码、业务 owner、导入边、SCC、架构基线、17+Manifest/九 helper/五 bootstrap/三 dropin、CI 或兼容退出条件；未重新运行 scanner。现役生产广泛免密仍阻断，未 retain/安装/激活。详见 [最新 0H 现场回执及维护窗口交接](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md#0h-2026-12-08--正式材料验收权限候选封存及维护窗口交接)。

## 2026-12-07 — FI-MAC-1B9D3-B1 正式发布回执（本地审阅）

仅补齐 R1 CI 与 main 晋级/CI 初次缺失后出现运行的证据、既有 S3 材料清单；未修改源码、发布流程、兼容退出条件或运行权限，依赖图/owner/12上下文/SCC/基线、固定安装集合不变。新 main seal 缺失为发布阻断，不是架构变更。未重新运行 scanner。

## 2026-12-07 — FI-MAC-1B9D3-B1-R1 历史状态受限兼容（源码 CI 已通过）

B1-R1 复用已有 installer→release_contract、deployment_plan→release_contract、release_task→deployment_plan 依赖；无新导入边、owner、SCC/业务债务、依赖包或安装集合变化。登记单一历史 state 读兼容 runtime.legacy-startup-race-state.v1；PR #3099 CI #7903 SUCCESS（api-static/api-tests/ops-checks等适用作业通过），未安装。

## 2026-12-07 — FI-MAC-1B9D3-B1-S2 生产现场回执（本地审阅）

B1-S2 新发现历史完成 reason 不匹配；记录阻断，未修改状态合同或依赖。

B1-S2 现场真实 Runtime/备份观察完成，17/17与4外部件匹配，生产 broad sudo 仍阻断；不改变 owner/依赖/权限/guard。

## 2026-12-07 — FI-MAC-1B9D3-B1-S2 生产只读取证（现场待补）

B1-S2 仅生产只读观测及现场取证准备，不改 owner、依赖、门禁或安装集合。

## 2026-12-07 — FI-MAC-1B9D3-B1-S1 正式发布基线审计（本地待审）

B1-S1 只读发布审计；main/dev 分叉、历史 archive seal 与现役应用观察不构成真实 Runtime 来源，未修改任何 owner、依赖、权限、guard 或固定安装集合。

## 2026-12-07 — FI-MAC-1B9D3-B2-S1 现场容量级计时回执（本地审阅）

G3 Lab 一次 Root 人工快照计时349s、独立只读回执匹配、Mac 摘要核查95s（分段合计444s），容量级计时 CLOSED；未改 IAM/运行依赖或门禁，最小权限创建未测试，生产全链仍未验。

## 2026-12-07 — FI-MAC-1B9D3-B2-S1 快照计时准入（历史候选，计时已关闭）

PR #3098 CI #7901 SUCCESS / dev@b02e43c8；B2-S1 仅文档候选，依赖图、五 bootstrap、九 helper、原权限及协议均不变。无新运行角色/服务/自动化凭据交付。

## 2026-12-07 — FI-MAC-1B9D3-B2-R1 真实 AWS 字段受限兼容（历史记录，PR #3098 已合并）

B2-R1 同 Runtime/Ops 内四现有模块修复，Mac metadata/evidence 复用既有 observer 纯 predicate，固定隔离加载次序不变；VM 内镜像 predicate 避免跨 root/Mac 边界，五 bootstrap/九 helper 与依赖基线不变。无新增第三方依赖、跨业务边或权限。CI 未运行。

## 2026-12-07 — FI-MAC-1B9D3-B 现场准入准备（待审阅）

PR #3097 / CI #7899 SUCCESS / dev@04cff183；D3-B 仅本地文档与现场计划审阅，未改变源码、依赖、所有权、VM 安装合同或门禁。用户已批准方案 B（G5 正式 plan/status 安装后、恢复营业前）；仅变更验收顺序，未变更运行合同、依赖或 owner。独立业务准入控制须现场确认。B2 真实 AWS 系统盘字段与现有校验冲突，窄兼容待独立授权；未改运行源码或依赖。

## 2026-12-07 — FI-MAC-1B9D3-A 本地实现（历史记录，PR #3097 已合并）

同一 Runtime/Ops owner 内新增 Mac-only adapter、固定 loader/模块实例及 attempt guard，复用 D2 peer/transport 和原只读 evidence。没有新增 VM owner/交付件、跨业务上下文依赖或平行事务；既有依赖图/基线不变。本地实现待 CI，非现场准入。

## 2026-12-05 — FI-MAC-1B9D3 公共入口及现场准入预审（历史设计记录）

D2 PR #3096 CI #7897 全绿并合并 dev@443f4906。D3 拟在同一 Runtime/Ops owner 内增量公开 Mac adapter、固定 sibling loader、私有本地 attempt 日志；不新增 VM owner/helper、第三方依赖或跨上下文边。当前仅文档预审，依赖图未变化；权限合同待授权。

## 2026-12-05 — FI-MAC-1B9D2 本地实施（历史本地记录，PR #3096 已合并）

D2 在 Runtime/Ops 原 owner 内本地新增独立精确操作及 mode 原件，Mac 私有 peer 复用 transport/evidence/manual_operator/offhost；未引入新 VM 交付件、平行事务或跨业务上下文依赖。旧认证与 namespace/双锁保留；未运行 CI 或现场操作。

## 2026-12-05 — FI-MAC-1B9D2 活动准入预审（历史设计记录）

PR #3095 CI #7895 SUCCESS，dev@f736d335。拟在同一 Runtime/Ops owner 内扩展精确 root 操作身份与 mode 绑定、历史/stop-post 和 Mac 私有 caller，不增加 VM owner/交付件、平行事务或跨业务上下文；旧认证及 namespace/双锁保留。涉及活动权限合同，待明确授权；本批仅文档，无依赖图实际变化。

## 2026-12-05 — FI-MAC-1B9D1 私有离线编排

同一 Mac Runtime/Ops owner 增加 manual_operator，依赖已有 frames、AWS metadata、manual_witness/admission、evidence/offhost 私有文件保护；admission 内抽取同一 create-only 原件持久化逻辑并在 D1 轮次附加原件读回。没有新增业务 owner、跨上下文边、VM 依赖/交付件、公开入口或活传输，旧 v1/v2 合同不变；17+Manifest、九 helper、双锁不变。PR #3094 CI #7893 SUCCESS 合并 dev@0edd6cdf；本批 CI 未运行。

## 2026-12-05 — FI-MAC-1B9C 增量离线合同

Runtime/Ops 内原 VM validator/history/index 及 Mac frames/evidence/manual_admission/offhost/live guard 增量支持独立人工 v2；原 VM 无新模块依赖，Mac 同所有者内证据/索引仅在人工模式延迟调用批准原件复核。新增独立持久协议版本但非旧 v1 退役兼容路径（不收缩旧认证）。无跨业务上下文边、SCC、12-context 基线、17+Manifest、九 helper、双锁或部署拓扑变化；未接 live、公有 submit，未运行 CI。

## 2026-12-05 — FI-MAC-1B9C 接线边界审阅

PR #3093 / CI #7891 SUCCESS / dev@549e7aa9。VM 既有 snapshot review → offhost receipt → recovery review → tool write 路径意味着新增接受分支不能默认为活协议；Mac 既有 Review 在 1B9B 批准或拒绝后终止。拟在原 owner 内版本化合同和独立激活门，未改源码、17+Manifest、九 helper、双锁、等待、依赖图、业务边界或兼容路径，生产 NO-GO。

## 2026-12-05 — FI-MAC-1B9B Mac 离线决定存储

同一 Runtime/Ops owner 新增 manual_admission，依赖既有 manual_witness、frames 及 offhost 私有文件系统检查；不改变 offhost 索引权威或 VM 协议，不新增跨业务上下文边、SCC 或兼容路径；17+Manifest、九 helper、双锁、1800 秒等待不变。仅静态审阅，未执行架构测试。

## 2026-12-05 — FI-MAC-1B9A 人工见证协议差异仅文档审计

基于 PR #3092 CI #7889 SUCCESS、合并 `dev@9d9d8b45`，对原 VM `install_minimal_executor.py` 的快照 evidence、Mac `EvidenceReview` 和新离线 witness 比对，确认将来**需要**一个显式版本化人工见证接受分支而不能把旧 `authenticatedAwsSession=true` 改义。此阶段只记录两端协议及 1800 秒快照等待风险的选择，**没有**修改生产行为、跨上下文依赖、架构所有者、12-context 直接导入边、SCC、17+Manifest、九 helper、双锁或备份恢复。若用户授权后增量修改原 VM/Mac 外部协议，必须在该代码批再次审计 expand-contract 与变更影响。见 [FI-MAC-1B9A 审计](../runbooks/Runtime-FI-MAC-1B9-人工准入与VM协议扩展审计-20261205.md)。


## 2026-12-05 — FI-MAC-1B8 受限人工见证模型（无业务依赖图变化）

用户已授权受限人工见证路径的本地实现：新增 `ops/release/sanq_install_manual_witness.py`，只引用同所有者原 `sanq_install_frames` 与 `sanq_install_aws_metadata`，不新增 AWS API/CLI/网络、root helper、公开 submit、VM 协议或第二永久状态权威；结构检查仅报告人工声明并保留所有生产执行许可为 false。没有改变 12-context 业务所有权/直接导入债务/SCC、Manifest/双锁、应用依赖或部署单元。见 [FI-MAC-1B8 合同](../runbooks/Runtime-FI-MAC-1B8-受限人工见证离线合同-20261205.md)。

## 2026-12-05 — FI-MAC-1B7 手工 CloudShell B 路线选定（无代码或依赖图变更）

用户选择现有设备成本最低的 CloudShell **人工只读取证**，延后支持新版 AWS CLI 的本地 API/SDK 方案 A，直到以后更换开发电脑。当前仓库不引入 AWS 调用、凭据、权限、跨业务上下文或第二来源权威，既有 Runtime/Ops 源码原封不动；人工观察不会变成 `awsOriginAuthenticated=true` 或公开 `submit` 的准入事实。业务 12-context 边、SCC、原 VM 两锁及 Manifest、九 helper、容器/备份/支付状态、生产部署均不变。详见 [FI-MAC-1B7 人工方案](../runbooks/Runtime-FI-MAC-1B7-AWS认证来源实施方案评审-20261205.md)。


## 2026-12-05 — FI-MAC-1B7 AWS 认证来源设计，架构图无变更

本批只审核未来 `ops/release` 来源边界的**两种不同证据**：预认证 CloudShell 人工观察、受支持平台的真正 AWS CLI/SDK 只读 API 会话。当前 Mac10.15.8 无法运行 AWS CLI v2.21+ 官方支持安装；新增 AWS IAM/认证/网络适配及调用 `sanq_install_peer` 所需权限**尚未获得独立授权**。不改动 12-context 直接导入、业务所有权、VM helper/Manifest、双锁、持久数据、依赖清单、CI 或生产运行状态，原 `awsOriginAuthenticated=false` 门禁保持，`G5`/生产仍 NO-GO。参见 [FI-MAC 方案决议](../runbooks/Runtime-FI-MAC-1B7-AWS认证来源实施方案评审-20261205.md)。


## 2026-12-05 — FI-MAC-1B6 AWS 离线元数据字段交叉核查

新 `ops/release/sanq_install_aws_metadata.py` 在同一 Runtime/Ops 所有者内复用 `sanq_install_frames.Review`，只解析未经来源认证的 STS/Lightsail JSON 字节与随机 challenge 的字段一致性，不调用 AWS、引入 SDK、提权、创建/删除数据或开放首装 CLI；结果所有执行/来源认证许可均为 false。没有第二个 AWS/VM 业务权威、12-context 直接依赖图或债务基线变化，不改变原九个 VM helper、17+Manifest、两锁与业务服务部署单元。见 [FI-MAC AWS 离线合同](../runbooks/Runtime-FI-MAC-AWS元数据离线交叉核查-20261205.md)。


## 2026-12-05 — FI-MAC-1B5 私有 operator-peer 管道交接

只在 `ops/release` 内部添加 `sanq_install_peer.py`：依赖既有 Mac target/固定 SSH/profile、`sanq_install_frames/evidence/live/offhost` 的受限公共模型/实现；无跨 12-context 业务边界依赖，无新的 VM helper、sudoers 安装器、AWS 自动代理、常驻服务或第二持久状态权威。业务上下文图边、SCC、债务基线不变。公网 submit CLI 仍保持不可用，快照真实性/精确授权未合格时不能执行 VM 安装。见 [Runtime 安装合同](Runtime最小执行器工具交付与安装合同.md)。

## 2026-12-05 — FI-MAC-1B4 精确 sudoers 单命令候选渲染（本地）

本地新增的 `ops/release/sanq_install_sudoers.py` 是原 Runtime/Ops 范围的纯函数文本候选生成器及离线测试，不会创建 sudoers、调用云 API/SSH、执行 VM 安装或建立第二权限/安装状态权威。沿用已经冻结的固定解释器/脚本路径及 source/retention 识别，只增加开发侧候选审阅入口。未修改任何业务上下文、依赖、API、持久化格式、九个 helper、17/Manifest、架构图边、SCC 或债务基线；所有 sudoers 现场授权仍依原有独立门禁。见 [FI-MAC 安装合同](Runtime最小执行器工具交付与安装合同.md)。


## 2026-12-05：FI-MAC-1B3c 首次安装 root 原件查询公开 Mac 适配（本地）

本批仍仅落在原 `ops/release` Runtime/Ops 所有者内：`sanq_install.py` 对原已有 `installation-evidence-query` 增加准确 source/retention 绑定的非交互只读 SSH 适配，消费现有 root 查询摘要并严格保持 `installationComplete/canExecute/restoreProven=false`。不跨 Orders/Payments/Accounting 等业务依赖边界，不修改原 VM helper 语义、维护双锁、持久状态、Manifest、模块接口或 12-context 依赖图及债务计数。新客户端能力**仍须独立特权 allowlist / 来源审阅与 VM 工具安装**才能现场运行；既有私有 live submit 尚未公开。相关运行合同见 [Runtime 最小执行器工具交付与安装合同](Runtime最小执行器工具交付与安装合同.md)。


## 2026-11-22：Runtime G3 cloud-init / Lightsail 只读根因与离线测试

本批在既有 Runtime/Ops 范围新增 cloud-init 25.2 与 Lightsail user-data 追加机制的**纯离线特征模型测试**，并编写 G3 候选及风险门禁文档；没有新增生产脚本、root helper、unit、CI workflow、业务上下文依赖、运行状态 authority 或平台 SSH 配置所有者。既有 12-context 依赖图节点、直接导入及债务计数不变。源码 CI、AWS 动态复测与生产 sudo 切换均未通过/未执行；详见 [G3 方案](../runbooks/Runtime-G3-cloud-init与Lightsail幂等性收口-20261122.md)。

## 2026-11-03：Mac Runtime 人工 sudo TTY transport（本地代码）

只在既有 Runtime/Ops 的 Mac 入口新增独立人工 `sanq_deploy_manual.py` 和 shell launcher，复用原同 owner 非交互客户端解析、配置、身份和安全 SSH 参数；原 `sanq_deploy.py`、VM 执行器、backup helper、部署单元和公共业务 API 保持不变。新增的安全交互边界为受显式人工控制的 TTY 与远端 `sudo -k -p`，不新增第二执行/状态权威、不引入业务上下文跨边导入、数据库、云服务或常驻控制器。现有 12-context 依赖图节点/SCC/债务基线未改变；外部 sudoers 切换及生产安装仍需单独审批，原 CLI 自动化不应视为已兼容新密码策略。详见 [Mac 入口](../runbooks/Runtime最小执行器Mac入口.md) 与 [权限切换预案](../runbooks/runtime-ubuntu-sudo-password-cutover-readiness.zh-CN.md)。

## 2026-11-02：FI-MAC-1B3b root 只读查询最小实现（本地待审）

用户批准 A 类受限权限入口代码开发。新入口只添加到原 Runtime/Ops 安装 owner 的 `install_minimal_executor.py`，调用同 owner 既有原两锁、原件恢复与来源审阅器和固定 systemd show 读客户端；不新增业务模块导入、共享合同、数据库/容器/HTTP 依赖或第二状态权威。未更改 sudoers、Mac 公共 CLI、持久化结构，故 12-context 依赖基线不变。历史 cleanup 成功与来源/恢复的独立事实仍待验收，不能升级完成语义。

## 2026-11-01：FI-MAC-1B3b root 私有原件权限评审（本地设计）

PR #3078 CI SUCCESS、已合并 `dev` `c71cd2ea`。本批只在 Runtime/Ops 文档设计可信 VM 只读取证边界：现有 root `_private_session`、两把独占锁、固定事务目录与 `completion.json` PRE-CLEAR 语义不可由 Mac 非特权 status 替代；需单独批准新增特权入口或人工 root 现场取证。没有新增代码、导入、权限、CLI、业务/数据库/部署单元、依赖图节点或第二状态权威，12-context 基线不变。详见 [权限评审](Runtime首次安装可信只读取证权限评审.md)。

## 2026-11-01：FI-MAC-1B3a 只读安装 PRE-CLEAR 原件摘要模型（已合并 dev）

Runtime/Ops Mac 侧新增纯内存 `sanq_install_result.py`，仅消费未来经独立可信采集的 VM 原件字节，复核既有 intent→writers→recovery→snapshot→offhost→pre-clear completion 部分摘要/代次约束，不写 VM 或建立第二安装 authority。当前无法证明 maintenance marker 清除、运行状态/来源或恢复；不增加公有 CLI/特权路径、业务依赖、Docker/Compose/数据库对象或权限，原 12 上下文依赖关系不变。前一 FI-MAC-1B2d PR #3077 已经 CI SUCCESS 合并 dev。

## 2026-11-01：FI-MAC-1B2d Mac 私有单代次活管道（已合并 dev）

继续归属 Runtime/Ops：新增受限 Mac-only `sanq_install_live.py`，仅组合既有 `sanq_deploy.py` 的固定主机/密钥/SSH Agent 参数与 FI-MAC-1B2a/b/c 三个证据/原件模型；没有业务上下文依赖、第二安装状态权威、VM helper 或生产守护进程。新传输路径不会接入现有普通 `sanq-install` 或 `sanq-deploy` 公共命令。系统公共权限、DB/Schema、17+Manifest、原两锁及唯一应用权威不变；未来真实首次安装另需权限和现场授权。原 FI-MAC-1B2c 已通过 PR #3076 CI 并合并 dev。

## 2026-10-31：FI-MAC-1B2c Mac 单代次离机索引与原生 ACK（已合并 dev）

Runtime/Ops 的离线 Mac 模型增加独立 `sanq_install_offhost.py` 本地文件同步边界；只消费已有 `Review` 与 `EvidenceReview` 的同一内存会话、原始第三帧索引和人工确认，使用原 VM v1 ACK 字段，**不新增第二安装权威或 VM 公共合同**。不连接 SSH/AWS、不改业务部署单元、业务依赖、schema、systemd、root/sudoers、17+Manifest 或永久状态；12-context 依赖图与基线未变化。真实 Mac、远端收件及生产验收仍未完成；PR #3076 GitHub Actions 已 SUCCESS。FI-MAC-1B2b PR #3075 已由 CI #7850 SUCCESS 合并 `dev` `ba5a07f7508a4b22444609c15134fc30d842b4c6`。

## 2026-10-31：FI-MAC-1B2b 只读快照证据比较（已合并 dev）

仅在 Runtime/Ops 的 Mac 离线评审侧新增 `sanq_install_evidence.py`，使用已合并的 `sanq_install_frames.py` 提供的同代次会话模型，不新增业务模块依赖、第二安装权威或 VM API/持久化表/常驻进程；不修改 root、SSH、AWS、Docker、systemd 或四个业务部署单元的职责及公共合同。该模块的校验通过只能说明结构匹配，所有云/发布/安装/恢复许可继续 false。生产与真实受控操作通道未开启。

## 2026-10-31：FI-MAC-1B2a 仅 Mac 受控安装请求协议模型（已合并 dev）

在 Runtime/Ops 原有所有权下添加独立离线模型 `sanq_install_frames.py`，只校验 VM 安装器已存在的 3 阶段请求原字节、身份绑定和单次会话顺序；无 SSH 执行、回复生成、状态持久化、服务/unit/sudoers、数据库/支付/业务模块依赖或迁移，不新增任何应用权威、依赖或 VM helper。未来的真实双向交互必须单独审查和按原权限边界连接，不得将该离线成功视为安装/恢复授权。

## 2026-10-31：FI-MAC-1B1 安装目标材料只读检查（本地待审）

在原 Runtime/Ops 所有权下为独立 Mac 首次安装客户端新增本地 `check-target` 预检：严格核本人 home 固定 AWS 目标文件权限/规范 JSON、VM v1 字段结构以及与已有受保护 SSH profile 的唯一目标与主机密钥绑定；不导入其他业务上下文、不建立第二状态权威或凭结构授予 AWS 来源、发布或恢复权限。不新增远端命令/VM helper/依赖/服务/数据库对象，12-context 依赖边界及基线未变化。FI-MAC-1A 已由 PR #3072 经 CI SUCCESS 合并 dev `6e9deea1`；本新增切片仅本地源码/模拟测试、CI 和 Mac 尚未验收。

## 2026-10-31：FI-MAC-1A 运行时只读适配器（本地待审）

在 Runtime/Ops 所有权内新增独立 Mac `sanq-install` 只读 systemd 首次安装 unit 观察端，复用现有 `sanq_deploy.py` 身份/SSH 适配器；不改变 VM 安装执行器、任何业务上下文、数据库/支付或 12-context 公共依赖图，不新增服务/部署单元/权限/Manifest/依赖。仅含 `status`；高权限首次提交/交互及持久结果核查继续 OPEN。MCP-workspace 未运行测试，CI/真机待审；参见 [FI-MAC-1A](../runbooks/Runtime最小执行器首次安装Mac状态查询.md)。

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

本批已静态审阅Runtime/Ops所有权，仅增加材料关联/验收范围输出，无模块导入、公共业务边界、SCC/允许项或直接依赖债务基线变化；未运行依赖scanner。

## D2 VM持锁离机索引确认与耐久回执（源码已合并）

**D2_OFFHOST_CONFIRMATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3046](https://github.com/sanqin888/sanqinMVP/pull/3046)最终head `31f0bfd01bdf08491a73de9bc668e1d1d80728c6` 经[CI #7783](https://github.com/sanqin888/sanqinMVP/actions/runs/40887429269)SUCCESS（4成功/6范围跳过；两条Release各1185、Runtime1080、既有C1回归412），已合并dev `335cb5b1a117716f993b22e3dcec03edda12d1b6`，无需CI修复；无生产/AWS操作。

基于[PR #3045](https://github.com/sanqin888/sanqinMVP/pull/3045)已合并dev `b241d21e1aa4fd906ccacf2a138d1c729be6c80d` 创建 `feat/runtime-minimal-offhost-confirmation-20261029`。新增私有 `_confirm_installation_offhost_index`：原两锁/完整目标与存储预检、意图/临时门禁/原ID停写、恢复包与snapshot-review耐久保存及现场复核后，从原件重算索引并生成本轮新transfer nonce，沿原活跃FD等待准确ack。旧回执入口不自动等待第二次输入；新原生bool开关要求完整前置，不接受导入ack/磁盘成功票据或resume。

复用原有界selectors/FD flags恢复/短写/单帧接收；普通快照请求默认仍≤4096字节，只有私有索引交接使用既定≤32KiB请求。底层原64KiB接收上限不变，严格ack解析再限≤16KiB；两次等待各自最多1800秒，不代表总维护时间承诺。每阶段前后重新启动300秒现场预算，核原件/来源/原意图、门禁/停写对象、DB/存储和恢复包；FD替换、超时、EOF、错nonce/hash/字节数或漂移沿FENCE_UNCONFIRMED保留，不自动重试或开启业务。

固定新增 `installation-runs/<installationId>/snapshot-offhost.json`，schemaVersion=1、kind=sanq-minimal-snapshot-offhost-receipt，精确12字段/≤128KiB，保存准确transfer/ack ASCII原字节、原review摘要、本轮ID、完整写出/收到时间及明确的信任/false许可。纯数据复核从原review+intent/writers/恢复二件重算索引，拒绝自洽改hash替换原件；时间必须在原review收到回复之后且本次写出≤收到ack。固定root:root/0600、父0700、5GiB余量、O_EXCL/nofollow、文件/目录fsync和完整读回/metadata重核。仅本调用栈持有准确原字节时owned/退出清单允许该成员；半写、读回失败或晚变均保留。

只有活跃ack比对、VM回执实际耐久保存及最终现场复核后，才返回OFFHOST_INDEX_CONFIRMED、offHostReceiptDurable/offHostRetentionConfirmed=true与requiresOffHostRetention=false；该确认明确限定operator-ssh-peer-durable-receipt，offHostLocationIndependentlyAuthenticated=false。既有不可变索引中的offHostRetentionConfirmed仍false，表示索引生成时状态，不回写其字节。AWS来源/可信时间/restore/snapshotAvailable/recoveryReady/canExecute仍false，requiresRecoveryValidation/requiresHostRecheck仍true；客户端持久化声明不代替准确拓扑的一致性/实际恢复证据。最终两份VM核验/确认回执均晚于快照，不能要求它们出现在该快照中。

新增22项真实双帧管道、一次性文件和主机模型测试，覆盖同锁且review/恢复包后交接、客户端实际写入、FD flags、完整写出回调、数据重算/原件与自洽hash篡改、错nonce/EOF/超时模型、通道替换、保存前后原件/存储漂移、等待超过旧预算、owned原字节/严格成员、短写/同步/读回/权限/链接/大小、部分保留、禁止重放与旧入口隔离。上述22项已随最终head两条Release各1185项通过CI；完成Python3.10 AST/符号/差异静态核对，MCP-workspace未运行lint/build/test，实际Mac/SSH/恢复仍未验收。下一步为真实恢复前置证据门禁/RECOVERY_READY，再接工具安装、永久门禁交接、Mac薄入口和D4统一隔离验收；不宣称已在实际Mac/SSH/生产完成交接。

本批为私有工具事务/协议的兼容增量，生产者与读者同bootstrap同步更新，仅新增固定确认回执；不改写历史intent/marker/writers、review或恢复包，不创建第二应用state/并行业务路径。PRIVATE_FILES四材料/RECOVERY_FILES二件、17+Manifest/250/300、九helper/三永久模板、依赖/业务schema与迁移保持；三组研究继续暂停，无生产/AWS操作。

本批已静态审阅Runtime/Ops所有权，仅将既有客户端确认协议接入bootstrap同一次owned流程，无模块导入、公共业务边界、SCC/允许项或依赖债务基线变化；未运行依赖scanner。

## D2 离机索引客户端耐久接收器（源码已合并）

**D2_OFFHOST_INDEX_RECEIVER_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3045](https://github.com/sanqin888/sanqinMVP/pull/3045)最终head `168699d42cbc27033e66961732e99d3993ee7c59` 经[CI #7781](https://github.com/sanqin888/sanqinMVP/actions/runs/40882535335)SUCCESS（4成功/6范围跳过；两条Release各1163、Runtime1080、既有C1回归412），已合并dev `b241d21e1aa4fd906ccacf2a138d1c729be6c80d`，无需CI修复；无生产/AWS操作。

基于[PR #3044](https://github.com/sanqin888/sanqinMVP/pull/3044)合并dev `cf99b573334eb6e1104c6ae73254748e2baf1d8f` 创建 `feat/runtime-minimal-offhost-index-receiver-20261029`。本批实现客户端索引交接的准备能力：既有索引生成器复用新增严格41字段解析器；私有transfer工厂生成独立随机32字节challenge并绑定准确索引hash/大小；客户端只在完成保存后生成确认帧。尚未把该协议接入VM原持锁等待/确认落盘链，不提升任何VM许可。

索引≤16KiB、transfer≤32KiB、ack≤16KiB，均规范JSON/严格字段/原生类型；逐项核摘要、source/安装/retention身份、账户/区域/实例/快照ARN、完整challenge名、可用区、规范UTC时间及固定材料路径，拒绝任意metadata或权限字段。客户端必须独立传入已验证SSH/本轮上下文六项：accountId、region、instanceArn、instanceName、installationId、snapshotReviewSha256；与输入不符即在IO前拒绝，不能从transfer自行建立“预期”目标。

私有 `_retain_snapshot_index_offhost` 只允许非root Linux/Darwin进程和原生true的机外操作员确认。调用者选已存在的绝对0700私有目录，逐级nofollow打开并保留/复核祖先FD身份；路径不来自VM帧，拒绝系统/生产路径、符号链接、歧义或不可信可写祖先。仅独占创建固定 `snapshot-index-<installationId>.json`、0600/单链接，短写循环、文件/目录fsync、完整读回及metadata/路径重核；不自动建目录、覆盖、删除或重试。Darwin还要求可用F_FULLFSYNC，文件/目录fsync之后执行，缺失或失败不降级；实际APFS/设备/SSH行为仍待D4。

只有全部IO和目录退出核对成功后，才返回绑定transferChallenge、installationId、review/index摘要及准确字节数的ack，clientIndexDurable/operatorConfirmedOffHost为true，canExecute/recoveryReady仍false。clientIndexDurable仅描述该进程实际系统调用/读回成功；机外位置依赖操作者及既有SSH上下文，不构成独立机器认证、AWS认证或存储硬件/真实恢复证明。索引原offHostRetentionConfirmed=false和全部false许可保持；VM尚未消费ack。断连/丢ack/部分文件均保留并阻断自动重放，未声明真正生产机外保存已完成。

新增22项纯数据、真实一次性文件与模型测试，覆盖所有必需字段/null、hash/ARN/名称/类型/权限/路径、独立上下文、实际短写与同步顺序、已有文件/链接/祖先替换、容量/读回/晚变/部分失败、Darwin能力/失败不回退、旧nonce确认拒绝、既有真实owned投影接新解析器及无VM命令/公开CLI。上述22项已随最终head两条Release各1163项通过CI；完成Python3.10 AST/符号和差异静态核对，MCP-workspace未运行lint/build/test，实际Mac/文件系统/SSH仍未验收。下一步把transfer/ack接入原持锁维护流，核准确VM回执并耐久保存确认，再落实恢复前置证据门禁和Mac薄入口/D4统一验收。

本批仅同bootstrap私有工具协议/用户侧索引文件的新增能力，旧索引41字段字节及既有VM入口行为保持，无旧数据回填、业务双读路径、依赖或业务schema/迁移；未改变PRIVATE_FILES/RECOVERY_FILES、17+Manifest/250/300、九helper/三永久模板或唯一应用state。三组研究继续暂停，无生产/AWS操作。

本批已静态审阅Runtime/Ops所有权，仅新增bootstrap内私有索引解析、客户端文件IO和确认帧，无跨上下文导入、公共业务边界、SCC/允许项或依赖债务基线变化；未运行依赖scanner。

## D2 快照核验耐久回执与离机索引（源码已合并）

**D2_SNAPSHOT_REVIEW_RECEIPT_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3044](https://github.com/sanqin888/sanqinMVP/pull/3044)最终head `c5947522d852ba6356e2cad393f4da362a15eeab` 经[CI #7779](https://github.com/sanqin888/sanqinMVP/actions/runs/40879127073)SUCCESS（4成功/6范围跳过；两条Release各1141、Runtime1080、既有C1回归412），已合并dev `cf99b573334eb6e1104c6ae73254748e2baf1d8f`。初次CI #7778重放测试的等待线程断言遮住预期维护拒绝；同PR仅给fixture透传exchange，重放分支禁止进入等待，未改源码行为或CI门禁。

基于[PR #3043](https://github.com/sanqin888/sanqinMVP/pull/3043)已合并dev `11d733b240d1af1a27bcec5c57a8d1f034e2f1a2` 创建 `feat/runtime-minimal-snapshot-review-receipt-20261029`。新增私有 `_retain_installation_snapshot_review`，只在原两锁、完整目标/存储预检、意图/临时门禁/原ID停写、恢复包耐久保存、活跃challenge内容核验之后保存本轮回执；原内存核验入口仍不写新文件。

固定新增 `installation-runs/<installationId>/snapshot-review.json`：schemaVersion=1、kind=sanq-minimal-snapshot-review，保存完整规范请求、准确回复原始字节的ASCII字符串、完整写出/收到时间和可重算的原内容结果。原始结果继续保留写入前requiresDurableSnapshotReceipt=true；只有本流程实际O_EXCL/nofollow创建、root:root/0600、文件及目录fsync、整件读回、写后metadata稳定和最终现场复核完成，才对外返回snapshotReviewDurable=true及requiresDurableSnapshotReceipt=false。文件≤192KiB，父事务目录0700，复用5GiB余量；不增加原归档上限或改变PRIVATE_FILES四材料/RECOVERY_FILES二件。

纯数据复核先对照原intent/writers/恢复tar及回执五项准确绑定，再从恢复包原件重算目标/存储和原意图观察摘要，重跑快照内容/时间校验并逐字节比较结果；不能仅信持久化成功标记。原事务owned记录/退出清单只在持有本次准确回执字节与完整恢复包时允许该固定新成员；缺失、替换、额外文件、半写、同步/读回/保存后漂移均阻断并保留实际证据，不自动清理、重放或开启业务。

生成≤16KiB固定字段离机索引，包含准确账户/区域/源实例/快照对象、本轮challenge、意图/writers/归档/回执/目标/核验原件摘要、source/retention身份和固定材料路径；任意AWS metadata、完整回复、配置/主机原件不回显。索引只是待Mac保存的内存投影，offHostRetentionConfirmed=false、requiresOffHostRetention=true；快照先于最终回执，snapshotContainsFinalReview=false。保存回执不证明已存机外、云来源认证、可信时间或DB恢复，snapshotAvailable/recoveryReady/canExecute/restoreProven仍false。

新增20项一次性文件/主机模型及纯数据/IO测试，覆盖准确同锁/停写/耐久顺序、原件重算、字段/绑定/规范格式篡改、只投影索引、显式owned证据、实际短写/同步/读回、权限/链接/容量、失败原样保留与禁止重放、保存后存储漂移、旧入口隔离和无公开CLI。上述20项已随最终head两条Release各1141项通过CI；完成Python3.10 AST/符号/差异静态核对，MCP-workspace未运行lint/build/test，真实平台/恢复仍未验证。下一步补离机索引的耐久接收确认与真实恢复前置证据门禁，再接RECOVERY_READY/安装，D4真实恢复/中断验收仍OPEN。

本批为私有工具事务的兼容增量：生产者/读者在同一bootstrap同步发布，只新增固定回执，不改写历史意图/marker/writers/恢复包或创建业务双控制路径；无依赖、业务schema/迁移、17+Manifest/250/300、九helper/三永久模板或唯一应用state变化。三组研究保持暂停，无生产/AWS操作。

本批已静态审阅Runtime/Ops所有权，仅新增工具事务记录及受限IO/数据投影；无跨上下文导入、公共业务边界、SCC、允许项或依赖债务基线变化，未重跑依赖scanner。

## D2 手动快照内容校验（源码已合并）

**D2_SNAPSHOT_CONTENT_VALIDATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3043](https://github.com/sanqin888/sanqinMVP/pull/3043)最终head `51a945e67d7f304a21e6f2f475284c86e708e098` 经[CI #7776](https://github.com/sanqin888/sanqinMVP/actions/runs/40870736100)SUCCESS（4成功/6范围跳过；两条Release各1121、Runtime1080、既有C1回归412），已合并dev `11d733b240d1af1a27bcec5c57a8d1f034e2f1a2`，无需CI修复；无生产/AWS操作。

基于[PR #3042](https://github.com/sanqin888/sanqinMVP/pull/3042)已合并dev `02dc3be9b3741024bc9ac31f5ad062992b0b89b9` 创建 `feat/runtime-minimal-snapshot-content-validation-20261029`。私有 `_review_installation_snapshot_content` 将已绑定目标/存储恢复包接入原同锁等待链：耐久包之后才发challenge，等待前后强制核目标原件/意图与完整现场；旧只读、恢复保存及未核验输入入口继续各自原行为。

新请求展示原账户/区域/实例、目标/存储摘要及完整 `sanq-runtime-<64位challenge>` 名称。单帧回复沿原六项绑定/64KiB/1800秒限制，内容逐项核手动快照ARN/完整名称、来源实例、available状态、区域、原生bool/int、明确空fromAttachedDisks及系统盘大小；快照可用区允许all或准确源可用区，分别保留。操作者须明确确认已认证AWS会话及完整challenge后创建，并声明准确对象/available观察时间；这些是人工声明，不构成服务端AWS认证。

完整请求写入FD后、开始读回复前记录本机UTC时间；创建/观察必须满足prepared≤完整写出≤createdAt≤available观察≤收到回复。输入选用带显式时区的RFC3339字符串、秒小数0–6位，规范到UTC微秒；拒绝无时区、未知-00:00、非法日期/偏移、超精度及epoch数值，不猜AWS数字单位。Mac薄入口尚未实现，未来须显式转换数字时间；操作者确认实际显示后创建。该顺序仅在本机/人工时钟信任范围内有效，时钟矛盾阻断，不宣称可信时间。

新增25项纯内容比较、真实管道和完整主机模型测试，覆盖all/来源区分、每个必需字段缺失/null、错账户/区域/来源/名称、pending/error/伪成功、附加盘/类型、人工声明、时区/精度/顺序、原绑定替换、原件漂移、完整短写回调、同锁且耐久包后等待、失败保留及禁止重放。上述25项已随本批两条Release各1121项通过最终CI；Python3.10 AST/符号及差异静态核对完成，MCP-workspace未执行lint/build/test，真实平台/恢复仍未验证。

通过仅返回内存 `SNAPSHOT_CONTENT_VALIDATED` 摘要和 `snapshotContentValidated/snapshotEvidenceValidated=true`，不回显任意AWS元数据或原件。awsOriginAuthenticated/trustedTimeProven/restoreProven/snapshotAvailable/recoveryReady/canExecute仍false，requiresDurableSnapshotReceipt/requiresRecoveryValidation/requiresHostRecheck为true；尚无快照核验磁盘回执或离机索引。下一步为耐久核验回执、离机定位及真实恢复前置门禁，再接安装。该私有同bootstrap输入属于内部原子增量，无新持久schema/兼容路径、依赖或业务迁移；17+Manifest/250/300、PRIVATE_FILES、九helper/三永久模板、唯一应用state及三组研究暂停保持，无生产/AWS操作。

本批已静态审阅运行时/运维所有权，未新增模块导入或改变公共业务边界、允许项、SCC及直接依赖债务；依赖图/基线计数无变化，未运行依赖扫描器，不把静态审阅称为重算通过。

## D2 目标存储原件与恢复包意图绑定（源码已合并）

**D2_STORAGE_RECOVERY_BINDING_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3042](https://github.com/sanqin888/sanqinMVP/pull/3042)最终head `c9c097e496573d3bbae85c57de11b3373add0f7c` 经[CI #7774](https://github.com/sanqin888/sanqinMVP/actions/runs/40859596784)SUCCESS（4成功/6范围跳过；两条Release各1096、Runtime1080、既有C1回归412），已合并dev `02dc3be9b3741024bc9ac31f5ad062992b0b89b9`，无需CI修复；未安装或执行生产/AWS操作。

基于[PR #3041](https://github.com/sanqin888/sanqinMVP/pull/3041)合并dev `db53bdaccce01cb110744fa055358c1f02f3a3de` 建立 `feat/runtime-minimal-storage-recovery-binding-20261029`。新增私有 `_retain_installation_target_storage`，在同一次原两锁/完整预检中捕获目标和存储原件，复用原意图、临时门禁、原ID停写、恢复包审计及成对耐久保存；当前不接快照等待、内容核验或安装。

恢复tar只增固定 `observations/pre-snapshot-storage.json` 成员及index.capture.snapshotStorage元数据：保存规范目标原始字节、公开SSH key原件/身份、两轮mountinfo、四次准确lsblk/只读SQL原stdout、目录/配置metadata、空表空间事实和写意图前完整观察。纯数据复核共用原验证规则重算facts，并将完整原观察摘要对照原intent.observationSha256；篡改后重算外层hash也不能替换该绑定。新owned流程强制require_target_storage=true，缺失原件不能降级为旧范围审计；旧格式与原入口保持原行为，不授予目标核验结果。

新增20项一次性文件/主机模型测试，覆盖同锁且意图前采集、冻结后/保存后复核、原件/metadata/命令/SQL/目标篡改、原观察摘要变动、缺成员/降级、字节预算、失败保留及禁止重放；旧23项测试只提取共享fixture准备方法，保留全部断言。完成Python3.10语法AST、符号/定义、差异与读回静态核对后，上述20项已随本批两条Release各1096项通过最终CI；MCP-workspace未执行lint/build/test，真实平台/恢复仍未验证。

本批按工具恢复归档的兼容增量扩展处理：读者/生产者同一bootstrap原子更新，保留历史证据格式；不是第二发布控制器或并行业务兼容路径。PRIVATE_FILES四材料、原意图/marker/writers/回执schema、现役17+Manifest/250/300、九helper/三永久模板、锁/owner/mode与原共享预算保持。单独只读facts仍保留requiresIntentBinding=true原值；新流程只在实际耐久读回及最终现场重核后返回snapshotStorageBoundToIntent/snapshotTargetStorageReviewed=true，snapshotAvailable/recoveryReady/canExecute仍false。快照内容核验、核验回执、安装/门禁交接、Mac入口及D4统一真实恢复/中断验收仍OPEN；三组研究继续暂停，无生产或AWS操作。本批仅Runtime/Ops工具恢复归档与审计增量，无跨上下文导入、所有权、SCC或12-context债务基线变化；未重跑scanner。

## D2 停写前目标与系统盘只读观察（源码已合并）

**D2_PRE_SNAPSHOT_STORAGE_OBSERVATION_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3041](https://github.com/sanqin888/sanqinMVP/pull/3041)最终head `cb7f490e96a00046fec26f612ceef849af03e4c7` 经[CI #7772](https://github.com/sanqin888/sanqinMVP/actions/runs/40819628612)SUCCESS（4成功/6范围跳过；两条Release各1076、Runtime1080、既有C1回归412），已合并dev `db53bdaccce01cb110744fa055358c1f02f3a3de`。初次CI #7771因测试辅助方法覆盖TestCase.run失败；同PR仅改命令模拟器命名，未修改源码行为或CI门禁，修复后最终head通过。

基于[PR #3040](https://github.com/sanqin888/sanqinMVP/pull/3040)合并dev `d7b27fe0e573a32dd637f8c03a0baeb70efc0368` 建立 `feat/runtime-minimal-pre-snapshot-storage-20261028`。在现有安装器内新增私有只读 `_observe_installed_snapshot_storage`：沿原两锁/全预检双次观察，将停写前操作者AWS实例/SSH目标材料与本机固定Ed25519公钥指纹、系统盘/固定宿主路径、PG15默认数据/WAL/表空间及配置位置绑定；只返回观察与摘要，不创建意图/门禁、不停写。

新增固定lsblk argv与原DB完整ID上的固定只读SQL，复用原300秒/单命令/输出预算；不接受调用者命令、设备路径或SQL。原始目标材料≤64KiB规范JSON且严格字段/原生类型/人工确认；源实例须唯一已附系统盘，区域/ARN/名称与既定目标一致。Linux只接受ext4/xfs根、单一普通disk/part及标准DockerRootDir；固定目录逐级nofollow并核路径/FD，拒绝分盘、同设备bind/子挂载、WAL/默认PG目录重定向、自定义/残留表空间及迁出PGDATA的主配置位置。设备名差异由明确的人工Linux系统盘绑定承载，不凭云盘名字或容量猜身份；awsOriginAuthenticated仍false。

新增23项一次性文件/主机模型测试，覆盖完整同锁只读组合、原入口隔离、严格目标/同名错ARN/错SSH key、磁盘/挂载/PG目录/表空间/配置重定向、采集中及两轮间漂移、准确命令allowlist/预算和无公开CLI。完成静态核对后，上述23项已随本批两条Release各1076项实际通过最终CI；真实主机/SSH/设备/AWS及D4恢复仍未验证，不把源码CI当生产通过。

新观察明确requiresIntentBinding/requiresHostRecheck=true；snapshotAvailable/recoveryReady/canExecute/restoreProven均false，原写意图/停写/恢复包/等待入口不调用新观察。本批按内部原子新增的只读观察能力交付，未改变持久schema、PRIVATE_FILES四材料、17+Manifest/250/300、九helper/三永久模板、唯一应用state、依赖或业务迁移；无生产/AWS操作。下一步在同一owned流程把目标/存储原始事实接入意图与恢复包审计，再接内容核验/耐久回执；D4真实设备/SSH/lsblk版本、实际完整DB恢复和中断验收仍OPEN。三组研究继续暂停、不取消。本批仅Runtime/Ops内部观察能力与命令allowlist增量，无跨上下文导入、所有权、SCC、债务计数或12-context基线变化；未重跑scanner。

## D2 手动快照内容核验合同（文档已合并）

**CONTENT_REVIEW_CONTRACT_MERGED_DEV / DOCUMENTATION_CI_VERIFIED / NOT_IMPLEMENTED / NOT_INSTALLED。**

本批[PR #3040](https://github.com/sanqin888/sanqinMVP/pull/3040)最终head `96396fc494fb2a7a43bc7997dbcca51af4c76051` 经[CI #7769](https://github.com/sanqin888/sanqinMVP/actions/runs/40777661283)SUCCESS（1成功/9文档范围跳过），已合并dev `d7b27fe0e573a32dd637f8c03a0baeb70efc0368`；两次提交包含完整8份文档，无源码CI修复或生产操作。

原文档批次基线为 `d6484c6d7216c32bacd9eb36a980296a25ed2152`（PR #3039），原分支为 `docs/runtime-snapshot-content-contract-20261028`；文档改动已按上述回执合并。已制定并复审[手动快照内容核验合同](Runtime手动快照内容核验合同.md)：要求停写前独立绑定SSH目标/实例，观察系统盘及完整DB/WAL/表空间覆盖，再核本轮challenge关联的新手动快照；区分字段一致与人工AWS会话核验。这些能力尚未实现，未证明生产磁盘覆盖；首版仍阻断附加盘、分离/远端存储及覆盖不明，不增加多盘编排。

本次续审对照最新安装器、24项等待测试、CI工作流/实际回执及AWS/PostgreSQL官方文档，补齐快照可用区all与区域分别比较、源/快照磁盘清单分开核验、DB仍运行时的一致恢复前置，以及拍照后回执须有离机索引的边界；同步发布手册与AWS owner入口。本批仍仅文档，未增加验证器、未改ready许可、源码、依赖、业务schema或既有17+Manifest/250/300；未执行项目测试或生产操作。下一步为停写前独立目标与设备/完整DB存储观察，再接内容核验及耐久交接；三组研究继续暂停、不取消。已审阅无上下文所有权、导入债务、SCC或12-context基线变化，未重跑scanner。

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

已审阅Runtime/Ops内部FD输入与同锁阶段续接，无新依赖、业务上下文公共边界、导入债务、SCC或12-context基线变化；未重跑架构扫描，计数沿用已合并基线。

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

已审阅Runtime/Ops内部字节审计与原解析主体提取，无新依赖、业务上下文公共边界、导入债务、SCC或12-context基线变化；未重跑架构扫描，计数沿用已合并基线。

## D2 私有目录清单与原缺失事实（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_PRIVATE_NAMESPACE_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3037](https://github.com/sanqin888/sanqinMVP/pull/3037) head `9114a8217588a974bd80ba92994ae7bfdfdd0393` 经[CI #7762](https://github.com/sanqin888/sanqinMVP/actions/runs/40761211135)全绿（4成功/6范围跳过；Release默认Python与3.10各1008、Runtime1080、既有C1回归412），合并dev `f561319216da20fb88fc9d702f8020d35aec0dc1`，无需CI修复；未执行生产操作。

本批从[PR #3036](https://github.com/sanqin888/sanqinMVP/pull/3036)已合并dev `39bc6a5dee82b2a638c3494d7022e68ac9f84d84` 建立 `feat/runtime-minimal-recovery-private-namespace-20261028`。恢复原件采集在原两锁内增加deploy-state完整根清单、四固定目录路径/FD身份与完整指纹、maintenance原本为空、installation-runs原本缺失或为空的事实；开始/结束采集再次核对。不把本轮随后生成的marker、事务或临时门禁当旧原件。

根清单有界至多5项，仅jobs/plans/maintenance/installations及可选installation-runs；未知/重复/缺失项直接阻断。目录均nofollow、root 0700，路径与原持有FD必须匹配；原事务目录只能缺失或严格为空，任何残件继续阻断且不清理。规范privateNamespace事实只含固定目录原identity/fingerprint、originalEntries、空maintenanceEntries及可空installationNamespace，不保存新秘密字节，不增加磁盘记录或公开CLI。index打包须验证准确字段、原owner/mode、原生整数、identity投影及准确清单，不能漏掉或扩大原缺失事实。

恢复保存续接必须携带本轮采集的原namespace事实，并在写意图前重读完整事实一致。创建事务namespace时保留真实created结果：原本缺失必须由本次调用真正创建，不能收养中途出现的空目录；原本存在则必须保持原inode。之后在本轮state_matches/owned检查中只容许自身已知的根清单变化，持续核根/四原目录/事务namespace稳定身份；原有准确意图/marker/writers/recovery目录与成员证明继续检查，未用mtime例外放过未知目录或记录。

采集/写意图前漂移不产生停写动作；已开始变更后的异常继续按原保存ID尽力围堵并FENCE_UNCONFIRMED。归档/回执期间出现未知根或维护成员、事务namespace替换，都保留实际原件与空/部分/完整恢复包，不返回成功、不恢复策略/启动业务/删除证据或自动重放。新检查仅用于本轮完整恢复保存；单独意图/停写入口保持原范围，不接纳导入的事实作为执行许可。

新增23项模型测试：准确缺失/空事实、既有空目录inode、同锁只读无write/fsync/spawn、完整归档原事实、未知根文件/目录及旧事务残件、软链接/权限、采集后未知条目/空目录出现、创建竞态拒绝收养、原空目录替换、写意图前plan漂移、首个停写动作后未知根及保存后根/maintenance/namespace晚变、严格事实解析/打包、缺原事实的续接拒绝、旧停写入口不启用新采集。既有恢复保存的晚期plan漂移测试改为首个writer动作后注入，继续断言FENCE_UNCONFIRMED及保留停写证据；新测试另证明采集后、意图前plan变化提前阻断。完成静态AST/名字/方法/空白、差异与准确读回核对后，上述23项已随本批两套Release各1008项通过CI；真实系统验收仍OPEN。真实inode/权限、SIGKILL/重启及大材料资源/300秒预算仍属D4。

本批补齐固定私有根清单及原缺失事实，completePrivateStateCaptured、recoveryReady、snapshotAvailable、readyToInstall/canExecute仍false。下一步统一对照恢复范围并接停写后准确Lightsail手动快照available核验，再进入RECOVERY_READY与工具安装；永久门禁、旧应用核验交接、Mac薄入口和D4真实隔离验收仍OPEN。17+Manifest/250/300、九helper/三永久模板、原四材料及唯一应用state权威保持，无依赖包/业务schema变化。三组研究暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

已审阅Runtime/Ops内部目录观察与owned检查，无新依赖、业务上下文公共边界、导入债务、SCC或12-context基线变化；未重跑架构扫描，计数沿用已合并基线。

## D2 恢复包保留全部历史交付材料（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_MATERIAL_HISTORY_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3036](https://github.com/sanqin888/sanqinMVP/pull/3036) head `0ecc13c5bdc5bf8b9bdfc277417142a042ca0f6e` 经[CI #7760](https://github.com/sanqin888/sanqinMVP/actions/runs/40759140082)全绿（4成功/6范围跳过；Release默认Python与3.10各985、Runtime1080、既有C1回归412），合并dev `39bc6a5dee82b2a638c3494d7022e68ac9f84d84`，无需CI修复；未执行生产操作。

本批从[PR #3035](https://github.com/sanqin888/sanqinMVP/pull/3035)已合并dev `54209c55d6dfb2c7883f2d7f4d32b834c239a82a` 建立 `feat/runtime-minimal-recovery-material-history-20261028`。安装前原件采集从“本次retention四材料”扩展为installations目录中全部已完成retention，保留每组四份准确原字节、文件metadata、组目录及共同namespace完整指纹。固定PRIVATE_FILES四成员和各自格式保持；无历史版本选择、保留清理、恢复执行或新CLI。

扫描至多64个严格64hex目录，root 0700、四文件0600/nofollow/单链接；四成员齐全、大小预算、原目录与文件身份、规范retaining/retained记录、内容派生retentionId及两归档摘要/长度必须一致。读取前先检查本组声明大小，所有组继续受原48MiB来源总预算，打包时原件加宿主观察仍共享48MiB，原2100成员/56MiB归档/2MiB index/300秒截止保持。超预算直接阻断，不删历史、不选“最近一份”或静默漏项。未知名称、额外/不完整成员、坏记录、链接、权限或读取中替换均保留并拒绝。

历史交付包和旧Runtime归档仅按原记录核对字节/摘要，作为恢复数据保留；不执行/导入/解压其内容，也不把历史材料记录当当前安装许可、当前应用版本或历史Git来源重新证明。本次目标材料原新鲜来源审阅继续独立执行。原件清单新增retainedMaterialDirectories/retainedMaterialNamespace事实，打包固定路径集合只允许这些已审组的准确四文件，要求含本次retention；不能遗漏已声明组或任意扩展路径。

同一次原两锁、门禁前内存采集完成后，已确认停写的恢复保存阶段在生成归档前及成对保存后重新采集全部历史原字节/metadata/目录/namespace并比较。晚期增删、同字节替换或篡改均FENCE_UNCONFIRMED；保留实际原意图/marker/writers、临时门禁、已停止原容器及空/部分/完整恢复包，不启动业务、清理记录或自动重试。对外仍只返回摘要；旧单独停写入口默认不扫描额外历史。

新增25项模型测试，覆盖全部组原字节/摘要/目录、只读且数据不执行、摘要不泄露或授予许可、同锁完整保存/index/回执绑定、未知/缺失/额外成员、目录与文件软链接/硬链接/权限、坏JSON/缺字段/内容或身份不一致、组数/读取前字节预算、两轮采集间同字节文件替换、读取中同字节目录替换、停写后新增历史、回执后历史篡改的持久证据/禁止重放、打包缺组/未知路径及旧入口行为。完成静态AST/名字/方法/空白、差异和准确读回核对后，上述25项已随本批两套Release各985项通过CI；真实系统验收仍OPEN。真实系统上历史规模、内存/重复读取和300秒预算仍须D4验证。

当前只关闭了已完成retention历史材料的漏采缺口，不把completePrivateStateCaptured、recoveryReady、snapshotAvailable或readyToInstall/canExecute改为true。其余私有namespace/缺失事实的完整范围审计与停写后准确Lightsail手动快照available绑定仍OPEN；随后才可达到RECOVERY_READY并进入工具安装。永久门禁、旧应用核验交接、Mac薄入口及D4统一真实隔离验收仍OPEN。原17+Manifest/250/300、九helper/三永久模板、唯一应用state权威、依赖包与业务schema保持；三组研究暂停、不取消，未执行生产预检、停写、安装、AWS或数据库写操作。

已审阅Runtime/Ops内部扩展，无新依赖、业务上下文公共边界、导入债务、SCC或12-context基线变化；未重跑架构扫描，计数沿用已合并基线。

## D2 恢复包保留宿主原始观察（源码已合并）

**2026-10-28 当前进度：D2_RECOVERY_HOST_OBSERVATIONS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3035](https://github.com/sanqin888/sanqinMVP/pull/3035) head `138815e7ccf4b53baba9bffde26ae0156bcb9d5c` 经[CI #7758](https://github.com/sanqin888/sanqinMVP/actions/runs/40733769666)全绿（4成功/6范围跳过；Release默认Python与3.10各960、Runtime1080、既有C1回归412），合并dev `54209c55d6dfb2c7883f2d7f4d32b834c239a82a`，无需CI修复；未执行生产操作。

本批从[PR #3034](https://github.com/sanqin888/sanqinMVP/pull/3034)已合并dev `04b3e098bdeae866c3dd26ee90c43302bbda1263` 建立 `feat/runtime-minimal-recovery-host-facts-20261028`。内部恢复保存流程在原两锁、完整预检之后，写意图/marker和临时门禁之前，保存原四容器、实际镜像、Compose导出与展开配置、Docker engine/volume/network以及四unit已加载属性的固定只读命令原始stdout。复用原Docker、环境/网络绑定、有效端口/健康检查及systemd验证器，结果必须与本轮基线一致；采集失败或漂移在任何安装写入/停写前阻断。原只读观察和单独停写入口默认不额外采集。

原始输出随既有recovery.tar保存为observations/pre-install-host.json，不新增磁盘记录或CLI。该规范JSON保存命令argv/原stdout及所对应的既定基线摘要，准确绑定writers中的原四ID/镜像/策略/生命周期/config/mount与engine摘要；完整固定命令集合必须出现，拒绝任意对象、exec/stop/reload等命令及权限字段扩大。归档仅保留输出，不把argv当恢复脚本执行。Compose导出的$$和实际环境中的$分别原样保存，不在归档时再转义或解码。输出可能含数据库URL/凭据，沿用root 0700目录、0600归档/回执与完整耐久读回；对外结果只返回摘要。

原文件scope和两项内存捕获结构供既有只读源采集保留；完整保存流程改用pre-install-files-and-host-observations，第三项仅为本轮私有原始观察字节。index新增hostObservations的固定member/hash/bytes、preGate=true和completeHostStateCaptured=false；原文件capturedBytes仍只计原件，原件加观察合计受48MiB限制。观察另限128次、单次原2MiB、总8MiB，继续共享原300秒截止、2100成员/56MiB归档及2MiB index预算，不增加执行或权限通道。归档/回执原格式与未知保留规则保持；少观察原件、错摘要、字段或范围不一致均拒绝打包。

这只补齐当前受限预检使用的原始宿主观察，未证明全部Docker可选配置、全部manager属性/vendor文件来源、镜像离线恢复、DB应用凭据真实登录或完整私有历史。completeHostStateCaptured/completePrivateStateCaptured、recoveryReady、snapshotAvailable、readyToInstall/canExecute仍false，不形成第二应用版本权威，不允许覆盖工具或自动恢复业务/旧盘。后续补齐其他历史retention/私有材料范围及停写后准确Lightsail手动快照available核验，再达到RECOVERY_READY；工具安装、永久门禁、旧应用核验交接、Mac薄入口及D4真实隔离验收仍OPEN。

新增15项模型测试，覆盖私有原输出/摘要分离、同锁且门禁前采集、原意图/writers/index/回执绑定、Docker与有效加载属性漂移、只读客户端失败、独立/共享预算、缺失原件/错metadata/扩大权限、坏JSON/重复/非有限值/非规范编码、任意对象与变更命令拒绝、Compose导出与实际环境美元原字节、旧入口不采集；既有22项恢复保存测试更新采集观察点，失败保留/读回断言保留。仅执行静态AST/名字/方法/空白、差异与准确读回核对后，本批15项及更新的既有22项已随两套Release各960项通过CI；真实系统验收仍OPEN。D4须验证新增采集在真实主机上的资源/300秒预算、Compose版本差异及崩溃/重启恢复边界。

无17+Manifest/250/300、九helper/三永久模板、原四材料、依赖包或业务schema变化。三组研究继续暂停、不取消；未执行生产预检、停写、安装、AWS或数据库写操作。

已审阅Runtime/Ops内部实现，无新依赖、业务上下文公共边界、导入债务、SCC或12-context基线变化；未重跑架构扫描，计数沿用已合并基线。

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

已审阅Runtime内部归档格式/接线：12上下文owner/SCC/直接导入债务和依赖图基线无变化；未重跑scanner。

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

已审阅本批Runtime内部只读采集：12上下文owner/SCC/直接导入债务及依赖图基线无变化；未重跑scanner。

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

已审阅Runtime内部接线/客户端边界：12上下文owner/SCC/直接导入债务和依赖图基线无变化；未重跑scanner。

下一步核此阶段CI及未知边界，接停写后手动快照available/完整旧工具恢复实物的RECOVERY_READY。逐文件工具安装、永久门禁、原应用核验/最终交接、Mac薄入口和D4统一真实隔离验收仍OPEN。17+Manifest/250/300、原四材料、九helper/三永久模板、依赖包、业务schema及唯一应用state权威保持；三组研究继续暂停、不取消，未执行生产预检、停写、安装、AWS或数据库写操作。

## D2 原容器与重启策略耐久保存（源码已合并）

**2026-10-28 当前进度：D2_SAVED_WRITERS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3031](https://github.com/sanqin888/sanqinMVP/pull/3031) head `afb7a2132318aee338fa0fb6b5a5872f42b6bc49` 经[CI #7750](https://github.com/sanqin888/sanqinMVP/actions/runs/40709444423)全绿（4成功/6范围跳过；Release默认Python与3.10各883、Runtime1080、既有C1回归412），合并dev `c1bbff97a3c28a867ec16ca29afa2053ba2f71cd`，无需CI修复；未执行生产操作。

本批从[PR #3030](https://github.com/sanqin888/sanqinMVP/pull/3030)已合并dev `39d61bda9474b9e305bd11800f8563e323ca1313` 建立 `feat/runtime-minimal-saved-writers-20261028`，续接本轮原两锁、全套新鲜观察、独占意图/marker及临时门禁有效加载。仅内部 _save_installation_writers 开启保存阶段；原意图/门禁入口默认不写新记录，无公开CLI或旧事务resume。

在本轮私有事务目录create-only耐久保存writers.json，仍为root:root 0600、nofollow/单链接、16KiB预算、完整短写、文件/目录fsync及FD/路径身份读回。准确九字段：schemaVersion=1、独立kind=sanq-minimal-executor-saved-writers、installationId、intentSha256、applicationSha、dockerEngineSha256、containers、createdAt、canExecute=false。containers准确四角色：三原写入者与db观察锚点，保存完整64位ID、imageId、原restartPolicy、restartCount、startedAt及配置/挂载摘要；原策略不被改成no。严格拒绝重复/未知字段、错时间/JSON、短ID、重ID、API/worker镜像不一致及坏策略。

记录绑定原意图准确字节。本次owned记录证明只在耐久写入/读回成功后留在当前调用栈中；namespace和退出检查只接纳该准确原件，不从已有文件导入许可。保存后重新核来源、四材料、完整宿主稳定观察、准确marker/事务/原目录及有效门禁；记录未知、晚期漂移或残件均阻断并保留，不清理、覆盖、补写或自动重放。原PRIVATE_FILES四材料、普通namespace任意事务阻断及应用唯一state权威保持。

新增纯argv构造器只允许三保存角色的固定update --restart=no及stop --time 30，目标只能取绑定记录里的完整原ID；db/任意名称/动作拒绝。该函数不执行命令，原只读及共同有界客户端仍拒绝这两类变更，尚未接入停写执行器。结果仅INSTALLATION_WRITERS_SAVED及摘要，writersFrozen/canExecute/readyToInstall/hostPreflightComplete/operationSuccessProven仍false、requiresHostRecheck=true，不是停写完成或恢复就绪证明。

新增18项完整组合/格式模型测试，覆盖原两锁/门禁先后、四原对象与策略不变、旧入口默认不写、第二次拒绝、部分写入/同步未知、保存后主机/意图/未知成员漂移、原意图摘要绑定、严格格式/角色/ID/镜像/生命周期/策略、权限及链接、纯argv限制/既有客户端拒绝、准确owned原件证明和严格开关/无CLI。临时文件/锁为真实对象，GitHub/Docker/manager/根锚点为模型；仅Python3.10 AST、名字/方法/空白及差异/准确读回静态核对，上述18项已随本批CI在两套Release各883项中通过；真实系统验收仍OPEN。

已审阅本轮Runtime内部格式/接线；12上下文owner/SCC/直接导入债务与依赖图基线无变化，未重跑scanner。

下一步将已保存原件接到受限disable-restart→stop编排，逐次新鲜身份与门禁复核、故障只尽力处理保存ID并保持FENCE_UNCONFIRMED；真实停写仍OPEN。停写后手动快照available/完整旧工具恢复实物、逐文件安装/永久门禁/旧应用核验交接、Mac薄入口与D4统一真实隔离验收仍OPEN。无17+Manifest/250/300、九helper/三永久模板、依赖包或业务schema变化；三组研究继续暂停、不取消，未执行生产/数据库写操作。

## D2 原两锁内临时门禁加载（源码已合并）

**2026-10-28 当前进度：D2_OWNED_GATE_LOAD_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**

本批[PR #3030](https://github.com/sanqin888/sanqinMVP/pull/3030) 最终head `7787d5f5618e06a3172c6d068e57e55b228b5fbd` 经[CI #7748](https://github.com/sanqin888/sanqinMVP/actions/runs/40702042325)全绿（4成功/6范围跳过；Release默认Python与3.10各865、Runtime1080、既有C1回归412），合并dev `39d61bda9474b9e305bd11800f8563e323ca1313`。首轮两个坏marker模型暴露的底层JSON异常已统一为脱敏安装合同错误，证据保持/阻断规则不变；未执行生产操作。

基于已合并的[PR #3029](https://github.com/sanqin888/sanqinMVP/pull/3029) dev `38be9adcb89c800442badac54118a2c89b89b59e` 建立 `feat/runtime-minimal-owned-gate-load-20261028`。内部 _load_installation_deny_gates 只续接本轮完整新鲜观察和新写意图/marker，保持原job→plan两锁；无公开CLI、无旧事务resume。写门禁、reload及最终返回前核准确意图/marker原字节、唯一事务/维护全集、原目录身份和未决job；不接受导出dict或操作者布尔许可替代本轮观察。

三门禁create-only写入、耐久读回后，只允许固定 /usr/bin/systemctl --system daemon-reload。复用原有界进程IO主体，原只读Docker/systemd/runtime入口仍拒绝reload；共享300秒截止、单次30秒、两流合计2MiB及最小环境，失败只终止自身客户端组，不能推断manager动作被撤销。未知/非零/编码或输出异常保留意图、marker及全部门禁原件，无清理、重放或恢复业务。

reload后核准确文件/有效加载属性并重做来源、四材料与完整现场观察。systemd对比只扣除本轮准确三DropInPaths和两个拒绝pre命令，其他有效属性摘要须与原基线一致；旧backup unit原件完整身份、systemd根稳定身份及所有非本轮override目录仍核对。原只读systemd/未决job验证主体提取复用，默认行为保持。实际三门禁证明单独返回，不将对比投影冒充旧配置仍有效。

仅上述内部阶段全部通过时，installationIntent.startupFenceConfirmed=true、outcome=TEMPORARY_DENY_GATES_LOADED；writersFrozen、canExecute、readyToInstall、hostPreflightComplete、operationSuccessProven仍false，requiresHostRecheck=true。尚无安装CLI或完整安装/完成交接；本批不停止容器/daemon、不改restart策略、不覆盖Runtime或写DB。准确原ID停写前仍须保存恢复依据并新鲜复核，不能由加载摘要单独授权后续动作。

新增20项组合/真实pipe客户端模型测试，覆盖原两锁跨度、默认意图路径、部分写入、reload未知/不重放、marker/job/namespace晚变、未加载、Docker漂移、非本轮有效属性/override/backup原件变化、同字节门禁替换、原空目录身份、固定命令/环境及输出预算/超时/非root。文件/锁/pipe为真实临时对象，GitHub/Docker/manager/根锚点等为模型。仅Python3.10 AST、全局名字/方法/空白审阅、三段提取主体AST等价及准确写回核对，首轮CI #7747（head 92dabe00b059bf1ed281e9e19dd79a656348b8e8）执行865项，两个坏marker故障模型因底层JSONDecodeError未统一为安装合同错误而报错；已仅修正该错误边界，继续保留原件并阻断。修复后最终head已通过CI #7748，两套Release各865项；真实系统验收仍OPEN。

已审阅本轮Runtime内部接线，12上下文owner/SCC/直接导入债务及依赖图基线无变化；未重跑scanner。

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

**2026-10-27 当前进度：D2_APPLICATION_BINDING_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增四容器有效环境与保存DB网络目标的只读比较，接原双锁、来源和主机双读；已通过PR #3016合并dev。

运行环境/就绪前置批已由[PR #3015](https://github.com/sanqin888/sanqinMVP/pull/3015) 最终head `bfe2517c464c68cdbec872871636f3232d051d3b` 经 [CI #7717](https://github.com/sanqin888/sanqinMVP/actions/runs/40584486112) SUCCESS（4成功/6范围跳过；默认Python与CPython3.10的Release各725，Runtime1080，准确CPython3.12.15既有回归412），无CI修复，合并dev `11deb05597f79b736b2a3a99f5509579a886878c`。下文该批原LOCAL/未运行描述保留为原审阅时点；此证据不代表现场安装或真实隔离验收。

仅新增containerEnvironmentObserved/databaseConnectionTargetObserved=true及摘要；applicationConfigurationObserved/hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven继续false，requiresHostRecheck=true。databaseLoginVerified/databaseMigrationParityProven/fullApplicationConfigurationProven=false：环境与网络目标一致不等于实际使用这些凭据登录、完整应用配置或迁移库存/历史一致。

归Runtime/Ops独立bootstrap内部原子新增观察能力，不涉及持久化/外部合同迁移；仅新增标准库ipaddress/urllib.parse使用，无依赖清单变更、九helper导入、反向依赖或第二版本权威。已审阅无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。66个既有函数/类定义保持，仅原观察主体加可选分支、Docker白名单多一个固定network inspect；固定17+Manifest/250/300、九helper/三drop-in、私有四文件和公开pack/verify/plan保持。

新增20项离线模型测试，覆盖组合只读/摘要脱敏、$/$$准确一次比较与原件不变、坏Env/重复键/超额清单、每角色实际环境漂移、镜像默认与Compose覆盖、DB必填/本地URL/编码凭据、API-worker不一致/web上游、网络身份/额外端点/主机DNS或hosts/别名歧义、地址/前缀/gateway/IPv6/IPAM、保存ID/config/mount/image晚变、两次合法网络替换、原两锁和晚期维护、旧接口默认不查询/严格开关/无新CLI及固定网络读取白名单与失败。仅静态Python3.10 AST、全局名字/重复方法/unittest.run钩子/空白和差异/读回；项目测试待CI，不把725当本批测试通过。所有Docker/systemd/GitHub/SQL/HTTP/root为模型，未执行现场检查或安装。

下一步核当前镜像迁移库存与Git准确对象/数据库历史一致，并收口剩余有效配置和主机预检；之后进入安装意图/临时拒绝门禁。准确原ID停写、手动快照available及完整恢复实物、逐文件安装/交接、D3 Mac薄入口与D4统一真实隔离验收/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、DB写入或生产安装。

**2026-10-27 当前进度：D2_RUNTIME_PREREQUISITES_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增运行环境、固定就绪地址和绑定原DB容器ID的只读历史观察，沿原两锁与来源/文件/Docker/systemd/备份双读；不运行迁移、生成依赖或写安装意图。

备份/宿主目录批已由[PR #3014](https://github.com/sanqin888/sanqinMVP/pull/3014) 最终head `f44df660676c6586d9bfd0de04091f492bdf6ef5` 经 [CI #7715](https://github.com/sanqin888/sanqinMVP/actions/runs/40581035319) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各705、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `a7b461dd8594c8c4497dbc7bf510380b55bd99bc`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或真实隔离验收。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅runtimePrerequisitesObserved/databaseHistoryObserved/readinessEndpointsObserved=true及稳定摘要。databaseMigrationParityProven=false、systemPythonProvenanceAuthenticated=false；hostPreflightComplete/installedBaselineObserved/c4StorageObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven及backupRestoreProven仍false、requiresHostRecheck=true。历史完成和HTTP 200不证明当前镜像完整迁移库存与数据库准确一致，也不替代当前应用配置/数据库连接绑定、完整来源或安装意图。预检只读项仍待收口，不生成可复用批准记录/第二版本权威。

归Runtime/Ops独立bootstrap只读主机预检，无新依赖包/常规helper/反向导入/第二版本权威，未导入九helper、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。原观察函数加可选前置分支，原共用客户端仅新增固定前置命令类别，其余60个既有函数/类保持；固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式和CLI不变。

下一步对齐当前镜像迁移库存/历史、有效应用配置与DB连接绑定等剩余预检合同，完成只读主机预检收口后接安装意图/临时拒绝门禁。准确原ID停写、手动快照available与完整恢复实物、逐文件安装/成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、现场预检或生产操作。

详见[交付合同及D2运行前置](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_BACKUP_FILESYSTEM_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增宿主固定目录、部署磁盘余量及最新本地DB备份的只读核对，沿原两锁和来源/源码/配置/Docker/systemd双读；不备份、恢复、复制业务数据或写安装意图。

systemd预检批已由[PR #3013](https://github.com/sanqin888/sanqinMVP/pull/3013) 最终head `359a1c22400a222f90facbe78480dee914c425ae` 经 [CI #7713](https://github.com/sanqin888/sanqinMVP/actions/runs/40578976996) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各685、Runtime1080、准确CPython3.12.15回归412），无本批CI修复，合并dev `fbbee891fba9820f31f3cf1d859d745286ee49f3`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或真实隔离验收。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅新增hostPersistentDirectoriesObserved/backupIntegrityObserved=true及filesystem摘要；backupRestoreProven=false，内部restoreProven=false。hostPreflightComplete/installedBaselineObserved/c4StorageObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven仍false、requiresHostRecheck=true。gzip完整和26h时效不等于SQL可恢复、全量VM恢复、DB业务一致性或AWS快照available；DB卷的Docker绑定观察不扩称宿主卷inode/全部C4证明。内存/系统Python与剩余就绪/DB只读前置尚未完成，观察结果不持久化成安装票据或第二版本权威。

归Runtime/Ops独立bootstrap只读文件预检，复用标准库gzip/hash/FD与原来源和锁方向，不导入九helper或执行现役/目标Python；无新依赖包/常规helper/反向导入/第二版本权威或12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式和CLI保持，原观察函数仅加可选filesystem分支，其余55个既有函数/类定义不变。

下一步补本机运行环境/内存及剩余就绪与DB只读前置，完成主机预检收口后接安装意图/临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移或现场生产操作。

详见[交付合同及D2备份/目录预检](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_SYSTEMD_BASELINE_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部systemd初次安装预检，沿原两锁、来源/源码/配置/Docker双读流程，核四个有效unit、未决reload/override和旧备份unit实物；没有安装/重载/停启服务或维护marker写入。

Docker/挂载批已由[PR #3012](https://github.com/sanqin888/sanqinMVP/pull/3012) 最终head `f20ede98945ae6ea2f740804f389d59410b7ac9c` 经 [CI #7711](https://github.com/sanqin888/sanqinMVP/actions/runs/40577327857) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各664、Runtime1080、准确CPython3.12.15回归412），合并dev `ca0507f522a6bb10f982f0e0e9746a6d902a62fc`。首次CI #7710因测试夹具run覆盖unittest.TestCase.run而中断；同分支仅将模拟方法及引用改名observe_command，生产代码/门禁未放宽。下文原LOCAL/未运行或修复待核仅为原审阅时点，仍未安装/真实隔离验收。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅新增systemdObserved=true及四unit稳定属性/摘要、两备份unit原件摘要和预留门禁不存在的事实；maintenanceGatesLoaded/backupIntegrityObserved、hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven保持false、requiresHostRecheck=true。vendorUnitBytesAuthenticated/backupTimerSourceAuthenticated=false：只观察加载路径/属性及本地timer实物，未扩展到OS来源研究或宣称timer有封存Git来源。尚未核备份gzip/时效、宿主挂载目录/资源及剩余就绪/DB项，不把unit空闲当成停写/快照或恢复就绪证明。

归Runtime/Ops独立bootstrap只读主机预检，无新依赖包/常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。原root文件读取提取共用主体、原Docker客户端提取共用主体并仅扩固定读取命令分派，原观察函数加可选systemd分支，其余43个既有函数/类保持；不导入九helper或执行现役/材料Python。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式及CLI不变；timer仅外部现役观察，不加入原17或变成第18成员。

下一步接备份完整性/26h时效、宿主uploads/sounds/backup目录实物与资源及剩余就绪/DB只读项；全部前置满足后再接安装意图/临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无业务schema/迁移、现场预检或生产操作。

详见[交付合同及D2 systemd预检](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_DOCKER_BASELINE_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部Docker/Compose只读观察，在原两锁与来源/源码/配置双读流程内，核当前四容器角色、健康和完整身份、实际应用镜像封存digest/OCI revision，以及DB卷和持久挂载。没有安装入口、维护意图或生产操作。

本批首次[CI #7710](https://github.com/sanqin888/sanqinMVP/actions/runs/40577015596) 在默认Python离线Release套件发现测试夹具将模拟Docker方法命名run，覆盖unittest.TestCase.run，套件于该类前中断。同分支仅将夹具方法及引用改为observe_command，生产代码/门禁不变；最终修复head与CI #7711/合并记录见上文；原待核仅为修复提交前时点，不把640或静态检查当本批通过。

配置原件核对批已由[PR #3011](https://github.com/sanqin888/sanqinMVP/pull/3011) 最终head `2c785b95396dfe88bff45840f8e3d95bb6f378b3` 经 [CI #7708](https://github.com/sanqin888/sanqinMVP/actions/runs/40575133829) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各640、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `12f3f840387229a22adf62035f486bcb63ae36e4`。下文该批原LOCAL/未运行仅为原审阅时点，仍未安装或完成真实隔离验收。

结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅containersObserved/composeExpansionObserved/containerMountsObserved/currentImagePairBound=true并返回稳定观察/摘要；applicationConfigurationObserved/applicationReleaseAuthenticated/c4StorageObserved/systemdObserved、hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven保持false、requiresHostRecheck=true。当前镜像仅沿原paired seal绑定，不等于全套当前main/CI/就绪证明；未核容器环境与Compose美元插值完整等价，未核宿主路径实物/资源/备份/systemd/SQL历史或公共就绪。返回结果不是第二版本权威、恢复包、停写证明或安装票据。

归Runtime/Ops独立bootstrap只读主机采集，增加selectors/signal/subprocess/time标准库；不导入九helper或执行现役/材料Python，无新常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/四私有材料格式及CLI保持，只有原观察函数加可选Docker分支，其他40个既有函数/类定义保持。

下一步补systemd有效units/override和原三外部文件事实、备份完整性/新鲜度、宿主挂载目录与资源及剩余就绪/DB只读项，全部前置满足后再接安装意图/临时拒绝门禁。准确原ID停写、手动快照available与完整恢复实物、逐文件安装及成功交接、D3 Mac薄入口、D4统一真实隔离/生产材料仍OPEN。三组研究继续暂停、不取消；无新依赖包/业务schema/迁移或现场生产操作。

详见[交付合同及D2 Docker预检](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_CONFIGURATION_FILES_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部配置原件只读观察：与原17源码核对共用原job/计划锁和来源前后复核，新增.env、唯一发布state及C4标记的原字节/元数据一致性检查。只返回摘要，不写安装意图、不安装或停服务。

现役Runtime源码核对批已由[PR #3010](https://github.com/sanqin888/sanqinMVP/pull/3010) 最终head `0824f2a0e14c956673903ae911f24a252b23de07` 经 [CI #7706](https://github.com/sanqin888/sanqinMVP/actions/runs/40573749428) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各620、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `b5bdddf4dba5fe0ee06ef781619c32b03d559093`。下文该批原LOCAL/未运行仅为原审阅时点，仍未现场安装或真实隔离验收。

配置与源码在同一原两锁内经来源刷新前后双读，原字节、inode、权限、账户身份变化均阻断，即使.env/state同时变成另一组相互一致值也不能沿用旧观察。结果仍INSTALLED_RUNTIME_FILES_OBSERVED，仅增加configurationFilesObserved=true及三个文件摘要/元数据、state中的应用SHA/phase；不返回原秘密、state正文或完整环境。applicationConfigurationObserved/composeExpansionObserved/applicationReleaseAuthenticated/c4StorageObserved/containersObserved/systemdObserved、installedBaselineObserved/hostPreflightComplete/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven均false、requiresHostRecheck=true。C4标记内容正确不等于真实卷/目录已验证，观察结果不持久保存为安装许可/恢复包。

归Runtime/Ops独立bootstrap文件观察，仅新增标准库pwd依赖；不加载现役/材料Python、不导入九helper，无新常规helper/反向导入/第二版本权威或12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in、D1/私有四文件格式及CLI保持；原_observe_installed_runtime复用主体，仅加内部可选配置双读，其他37个既有函数/类定义保持。

下一步接真实Docker/Compose展开、容器完整ID/镜像/挂载、备份与systemd/本机环境的只读预检；全部前置完成后再写安装意图并加载临时拒绝门禁。准确原ID停写、手动快照available/完整恢复实物、逐文件安装与成功交接、D3 Mac薄入口、D4统一真实隔离及生产材料仍OPEN。三组研究继续暂停、不取消；本批无依赖包/业务schema/迁移变更、实际主机预检或生产操作。

详见[交付合同及D2配置原件](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_INSTALLED_RUNTIME_OBSERVATION_MERGED_DEV / SOURCE_CI_VERIFIED / HOST_PREFLIGHT_PARTIAL / NOT_INSTALLED。**独立bootstrap新增内部只读现役源码核对：持原job/计划锁，刷新保留材料的来源与工具差异，逐字节核现役17+Manifest并重读身份。仅首次工具安装基线，已有九辅助件或Runtime目录内bootstrap（含悬空链接）要求另审，不覆盖；尚无主机安装或root CLI。

D2私有材料交接批已由[PR #3009](https://github.com/sanqin888/sanqinMVP/pull/3009) 最终head `078306e9e0dda594d283ee133129027c5832f4c8` 经 [CI #7704](https://github.com/sanqin888/sanqinMVP/actions/runs/40570561979) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各600、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `6f2378f23bfb80192f8f4f965daefccee98f8d4d`。下文原LOCAL/未运行仅为该批原审阅时点；源码CI不代表安装或真实隔离验收。

结果仅INSTALLED_RUNTIME_FILES_OBSERVED、installedRuntimeFilesObserved=true；installedBaselineObserved/hostPreflightComplete/readyToInstall/canExecute/authorizedToMutateProduction/operationSuccessProven仍false、requiresHostRecheck=true。旧Runtime sourceSha独立于当前应用SHA；不读取.env/唯一state/C4、不观察Docker/DB/挂载/备份/systemd或宣布无override。三drop-in原件/缺失事实仍待系统预检，九辅助件不存在只是初次安装冲突检查，不能充作完整恢复包或安装票据。函数只返回摘要/元数据，不保存或清理记录，不新建目录、不fsync、不停服务。

本批归Runtime/Ops独立bootstrap只读文件观察，沿installer→原D1来源校验/标准库FD方向；不导入九helper、无新常规helper/反向导入/第二版本权威、无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九helper/三永久drop-in及D1/D2私有材料格式不变，D1 CLI与原私有材料函数主体保持。

下一步补.env/唯一state/C4、实际容器完整ID/镜像/挂载/备份及systemd/本机运行环境预检，全部前置满足后才接安装意图/临时拒绝门禁；后续准确原ID停写、手动快照available与完整恢复实物、逐文件安装及成功交接、D3 Mac薄入口、D4统一真实隔离和生产材料仍OPEN。三组研究继续暂停、不取消；无依赖/业务schema/迁移、现场预检或生产操作。

详见[交付合同与当前D2进展](Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：D2_PRIVATE_MATERIALS_MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**独立installer新增内部root私有材料交接与只读观察：复制前后重新核D1来源/工具差异，在固定状态树持原job/计划锁，create-only保存材料包、旧Runtime原归档及准确保留记录，逐文件同步/读回。无root交接CLI、主机安装入口、维护marker或units变更。

D1材料与只读核验批已由[PR #3008](https://github.com/sanqin888/sanqinMVP/pull/3008) 最终head `3bef681194eaa49868eb20bc6190af25fbf9d973` 经 [CI #7702](https://github.com/sanqin888/sanqinMVP/actions/runs/40566184983) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各574、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `40aaf51b17eb738266990a9b8e5e230448164e90`。原LOCAL/未运行是原审阅时点；仍未安装/真实隔离验收。

归Runtime/Ops独立bootstrap私有交接，沿installer→原D1来源核验和标准库FD/flock方向；不导入九辅助件，原job格式仅独立只读识别，无新版本权威/helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。固定17+Manifest/250/300、九常规helper/三永久drop-in、D1材料格式保持，新增权限面只在源码中，未现场安装或授权生产执行。

新增26项模型测试未运行，仅静态与差异核对。材料私有保留不观察现役版本、不建立维护或授予安装许可；hostPreflightComplete/installedBaselineObserved/readyToInstall/canExecute均false，普通任务/原目录记录和D1 CLI保持。本批仅D2第一段私有材料交接，不代表D2安装器完成。下一步在独立bootstrap内接现役主机只读预检，再接安装意图/临时拒绝门禁、准确原ID停写/手动快照available、旧工具恢复实物及逐文件安装/成功交接；D3 Mac薄入口、D4统一真实隔离与生产材料仍OPEN。无依赖/业务schema/迁移或生产操作；三组研究继续暂停、不取消。 详见[交付合同及D2](../architecture/Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / HOST_INSTALL_NOT_IMPLEMENTED / NOT_INSTALLED。**新增独立交付工具ops/release/install_minimal_executor.py，仅pack/verify/plan。复用原17归档封存、准确main/CI/发布及固定Git对象，惰性材料含原归档、17+9+bootstrap共27份源码和三固定模板；重新核验来源后只输出材料/差异观察，所有安装/执行权限标志false。

交付合同已由[PR #3007](https://github.com/sanqin888/sanqinMVP/pull/3007) 最终head `5a703b4b4a309731f68a913ef42a271049eadd85` 经 [CI #7700](https://github.com/sanqin888/sanqinMVP/actions/runs/40562348239) SUCCESS（仅ci-change-scope成功，其余9作业按文档范围跳过；无Release/Runtime测试重跑），无CI修复，合并dev `43d270d0e6d290a95eaa2732918edcbec040c906`。文档合并不代表installer或生产验证完成。

独立交付工具归Runtime/Ops材料清点与只读核验，依赖已审阅build_bundle/versioned_release_contract/release_contract，不导入九辅助件，不由task导入或自更新。未修改既有执行主体、Bundle/schema/CI/publish/权限，无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

新增30项离线模型测试未运行，仅静态与差异审阅；pack是非root/create-only的材料输出，verify/plan不加载目标源码、不观察生产主机，不授予安装或续跑许可。D1本地源码尚未远端交付；D2主机安装、独立bootstrap root落地/临时门禁/恢复材料/逐文件交接、D3 Mac薄入口、D4统一真实隔离验收及生产材料仍OPEN。当前打包器来自操作者独立审阅的bootstrap，材料包不能认证正在运行的验证器自身；后续root阶段必须重新验真，不能提权运行用户staging。17+Manifest、250/300旧guard、九常规helper/三永久drop-in数量保持，无新依赖/业务schema/迁移或生产操作，三组研究继续暂停、不取消。 详见[工具交付合同及D1](../architecture/Runtime最小执行器工具交付与安装合同.md)。

**2026-10-27 当前进度：CONTRACT_MERGED_DEV / SOURCE_AUDITED / INSTALLER_NOT_IMPLEMENTED / NOT_INSTALLED。**完成原17+Manifest、九辅助件、三drop-in、状态目录和现有staging/历史来源/备份材料的源码核对，新增[工具交付与安装合同](Runtime最小执行器工具交付与安装合同.md)。本批仅文档，不修改Bundle/schema/权限/guard或生产文件。

回退异步任务批已由[PR #3006](https://github.com/sanqin888/sanqinMVP/pull/3006) 最终head `69950aa86bc35587ef86979a6e32a74ad33ba8de` 经 [CI #7698](https://github.com/sanqin888/sanqinMVP/actions/runs/40558256262) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各544、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `d1768dbd5af4375467d6e998dd7e031665b6f306`。原LOCAL/未运行是原审阅时点；仍未安装/真实隔离验收。

交付采用原已封存17归档加同准确main SHA的固定Git对象/模板，保留独立bootstrap审阅与root私有重验；transport清单不自证来源，不新设发布workflow/seal或版本权威。九辅助件和永久三drop-in独立交付，现有stage_bundle/plan_versioned_install不充当安装器，现有配置备份不能代替完整工具恢复实物。正式工具写入前拟先加载不依赖目标Python的临时拒绝门禁，逐文件替换后再转永久guard；该门禁、安装marker/记录、kit与installer均尚未实现。

下一步D1仅实现惰性材料与只读核验/计划；随后D2受限安装、D3 Mac薄入口、D4统一真实隔离验收和生产材料，均沿原第三批范围。本批未运行项目测试，仅源码/路径/清单及文档差异核对；未测现场Python/Compose/systemd/Prisma/故障恢复，未选择生产main SHA/归档/快照。无新helper/依赖/业务schema/迁移、owner/SCC/债务/scanner基线变化，未重跑scanner；17+Manifest/250/300保持，三组研究继续暂停、不取消。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原release_task新增submit-rollback与status-rollback，复用同一systemd任务、两锁、整体预算及原阶段主体。独立准确兼容摘要绑定run和StopPost参数；子任务缓存重采集后执行回退freeze/create/start/finalize，提交唯一rolled-back并最后清标记。无SQL容器/反向SQL、外层异常改写、自动重放或恢复。

回退交接批已由[PR #3005](https://github.com/sanqin888/sanqinMVP/pull/3005) 最终head `cfd05ec939d653f2bfd8fceee94d5718fdafdfed` 经 [CI #7696](https://github.com/sanqin888/sanqinMVP/actions/runs/40556088534) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各514、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `678d50dde7e7295da05c3e2857d8f019ff7d553a`。原LOCAL/未运行为原审阅时点；仍未安装/隔离验收。

Runtime/Ops未安装工具内部原子增量，task仍负责调度/上下文/编排/观察，沿task→guard/starter/finalizer/collector/plan/store/job方向；复用原SQL与普通阶段主体，无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。九helper/三drop-in仍须统一验真，旧工具签名拒绝；固定17+Manifest/250/300保持，受保护源改动必须走正式Bundle过渡。

新增30项模型测试未运行，仅静态与差异审阅。check-rollback仍业务只读、不排队；executionImplemented=true只指源码主线已接，executionRequested/canExecute/数据库兼容与事故恢复证明仍false。本批源码接齐受控回退异步主线，但尚未统一交付/安装或真实验收。下一步核对九helper/三drop-in与固定17+Manifest正式Bundle过渡的准确交付合同，再完成Mac薄入口及真实隔离的Compose美元往返、Docker/Prisma/PID1、SSH断开/SIGKILL、socket/daemon/reboot、故障/恢复/连续双发布验收。查询、SUBMITTED、COMMITTED或标记消失不是未知/事故续跑许可；旧程序可能已写数据，不能反向SQL或直接恢复旧盘。三组研究继续暂停、不取消；无依赖/业务schema/迁移文件及生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原finalizer新增内部finalize_rollback_ready，以独立准确兼容确认、原typed回退计划及同一v6/READY尝试复用原成功交接主体。先持久FINALIZING，再仅替换.env中的SHA、核目标配置/readiness和完整SQL历史，提交唯一rolled-back/rollback-verified；同步读回后只对保存三ID恢复原restart策略，重核后持久HANDOFF_COMMITTED并最后清标记。未知结果保留实际state/.env/维护证据，不重写PENDING或自动重放。

回退启动批已由[PR #3004](https://github.com/sanqin888/sanqinMVP/pull/3004) 最终head `604865cabea9ffcc009edbbcc32ae7d2fd56dbc9` 经 [CI #7694](https://github.com/sanqin888/sanqinMVP/actions/runs/40549990852) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各484、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `c0fad842056f46d644a6075840ebefa203bcbae7`。原LOCAL/未运行描述保留为原审阅时点；仍未安装/隔离验收。

Runtime/Ops未安装工具内部原子增量；沿finalizer→starter/guard/collector/plan/store/release/job方向，九helper数量不变，无反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。guard仅扩v6阶段白名单；原维护转换/IO、普通finalize入口、env/state原子写/同步/目标绑定及清理主体保持。旧v6读者会拒绝新阶段，九helper/三drop-in须统一验真；17+Manifest/250/300保持，不直接覆盖受保护文件。

新增30项模型测试未运行，仅静态与差异审阅；真实Docker/Prisma/Compose美元往返、SSH/SIGKILL/socket/daemon/reboot及安装/生产行为仍待隔离验收。内部函数只能供后续同一受控任务在前一阶段已知成功后调用，不能在现役VM调用未安装源码或依据查询快照续跑。本批仅完成内部回退成功交接；尚无异步回退submit/run/StopPost与状态接线或可执行回退CLI，check-rollback仍仅观察。下一步将回退各阶段接入原受控异步任务，保留独立兼容确认及未知结果阻断，再完成九helper/三drop-in统一交付、固定17+Manifest正式Bundle过渡、Mac薄入口和真实隔离故障/恢复/连续双发布验收。READY/COMMITTED或标记消失均不是未知/事故续跑或旧盘恢复许可，旧程序可能已写业务数据，不能反向SQL。三组研究继续暂停、不取消，无依赖/业务schema/迁移文件及生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原starter新增内部start_rollback_and_verify，持原job/计划锁及维护目录FD，核同一v6已登记尝试、typed回退计划、独立准确兼容确认、历史目标proof、唯一PENDING/旧.env配置/运行合同/备份/实际三ID和挂载。复用原启动/健康/固定readiness及失败收尾主体；先持久STARTING_CANDIDATES，再仅start保存三ID，重核后写CANDIDATES_READY，仍保留PENDING、维护与restart=no，不改.env/提交rolled-back或清标记。

回退创建批已由[PR #3003](https://github.com/sanqin888/sanqinMVP/pull/3003) 最终head `6bce17db6e5128ee792770b4a39b5a3db455f426` 经 [CI #7692](https://github.com/sanqin888/sanqinMVP/actions/runs/40546110736) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各461、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `7ee8c0a2b9648ca30e2a6f7b581ad67c29bd3e03`。原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

原starter→guard/collector/plan/store/release/job方向保持；新增_application_history仅分派v6准确回退原件/完整原历史，其余继续原迁移证明规则。guard仍拥有维护记录/转换/失败收尾，只扩v6阶段白名单，无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。新增23项模型测试未运行，仅静态审阅；17+Manifest/250/300保持。本批仅完成内部回退启动与READY，尚无回退成功交接、唯一rolled-back提交、原策略恢复/最终清标记、异步submit/run/StopPost及状态接线；check-rollback仍仅观察，原前向任务不能采用回退kind。查询到READY不是从未知/事故续跑或重放的许可，旧应用启动可能写业务数据，不能据失败恢复旧盘或反向SQL。下一步接同一原计划/兼容确认/维护证据下的成功交接，再完成异步任务、九helper/三drop-in统一验真、固定17+Manifest正式Bundle过渡、Mac薄入口和真实隔离故障/恢复/连续双发布验收。三组研究继续暂停、不取消，无依赖/业务schema/迁移文件或生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原guard新增内部prepare_rollback_candidate_containers，持原job/计划锁与维护目录FD，以原typed回退计划、独立兼容确认及同一v5/FROZEN尝试进入，共用原三服务create/register主体。重核当前完整SQL/history、准确历史目标proof、缓存旧API SQL/source和运行基线；先保留rollback scope升级v6/CREATING_CANDIDATES，再写唯一PENDING、固定--no-build/--pull never创建和登记完整三ID/image ID，不start或执行SQL。登记结束仍保留维护、PENDING和旧.env，数据库历史不删减。

回退停写批已由[PR #3002](https://github.com/sanqin888/sanqinMVP/pull/3002) 最终head `c219a2d8d319ffc8d84a3e1df5a573b99e6f8d77` 经 [CI #7690](https://github.com/sanqin888/sanqinMVP/actions/runs/40541893634) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各438、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `45220d9a0ddacf8be6d108badea3025298e8bf16`。原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

原guard→collector/plan/store/release/job/migration方向保持，_review_for_record按已验证marker选择固定validator，仍由guard拥有维护/创建/登记/收尾；无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。Compose导出值边界已更正：已查Docker Compose的config实现会对已插值导出内容统一将$写为$$；应用创建配置原样保留该导出值，本批撤回“再转义一次”的临时改动。迁移creation_config原先额外replace会把已转义URL再次转义，本批移除该重复层，并将旧迁移测试夹具改为实际导出形态及原样保留断言。字面$需要Compose转义的原则仍成立，但应只在正确的输入边界执行一次；此前迁移美元测试只验证替身输入，不能作为真实往返证明。目标现场Compose版本的config→私有stdin→容器环境精确往返仍待隔离验收，不据上游源码或离线字符串断言宣布已通过。 新增23项模型测试未运行，仅静态审阅，迁移原夹具/断言修正为Compose导出形态。本批仅完成内部回退创建与登记，v6只允许CREATING_CANDIDATES/CANDIDATES_REGISTERED/INCIDENT；没有回退启动/readiness、唯一rolled-back成功交接、恢复原策略/清标记或异步提交/执行接线。部分创建和未知结果保持真实PENDING/维护证据，不自动采用发现的ID、重放、反向SQL或旧盘恢复；创建成功也不代表数据库/业务兼容已证明。下一步接准确已登记旧容器的启动与就绪，再接成功交接及异步任务。统一九helper/三drop-in、固定17+Manifest正式Bundle过渡、Mac薄入口和真实隔离故障/恢复/连续双发布验收仍OPEN；三组研究继续暂停、不取消，无依赖/业务schema/迁移文件或生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原guard增加内部freeze_rollback_for_plan及锁内主体，持原job/计划锁和维护目录FD，核typed原件、独立准确兼容确认、缓存镜像现场重采集、时间/来源与实际三writer，再与普通更新共用同一arm/停写主体。新增未安装v5维护记录保存准确目标proof与确认摘要；先持久ARMED和原ID/image/restart策略，再仅对保存ID设restart=no并stop，重核后FROZEN。当前应用可已退出或不健康，未知/替换/额外对象仍阻断；不改唯一state/.env或执行SQL。

回退复核批已由[PR #3001](https://github.com/sanqin888/sanqinMVP/pull/3001) 最终head `ed3ee4af58f827fa10d3940d581915135dcea0d5` 经 [CI #7688](https://github.com/sanqin888/sanqinMVP/actions/runs/40538401235) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各417、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `07ba60c8b470c53a8eb30fb365741056f261b48a`。其原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

原guard→collector/plan/store/release/job/migration方向保持，仍由guard拥有维护记录/转换/失败收尾；新增v5只保留回退proof/确认，不新增发布权威或helper。原arm/停写/持久化主体提取后AST等价，v1–v4与前向分支保持，无反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。新增21项模型测试未运行，仅静态审阅。本批仅完成内部回退停写阶段，尚无回退任务提交、旧镜像create/register/start/readiness、唯一rolled-back交接或清标记；v5当前仅接受ARMED/FROZEN/INCIDENT，旧前向/SQL路径不能采用它。check-rollback仍只观察，不触发新停写函数；不从持久FROZEN推导重试/续跑许可，不自动恢复策略/服务、反向SQL或旧盘。下一步在同一原计划/兼容确认/维护记录下接回退候选创建与登记、启动就绪和成功交接，再接异步任务；统一九helper/三drop-in、固定17+Manifest正式Bundle过渡、Mac薄入口及真实隔离故障/恢复/连续双发布验收仍OPEN。三组研究继续暂停、不取消，无依赖/业务schema/迁移文件或生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原plan新增独立准确兼容确认及新旧现场审阅原件比对，collector新增show-rollback-sql，只展示当前数据库比旧镜像多出的已应用SQL。原task新增check-rollback <plan-id> --approve-compatibility <准确摘要>：持原job锁和计划锁，禁止未完结job/维护记录，缓存模式重新采集两镜像/两份SQL来源/现场基线，结束前重读原计划与门禁；只返回BASELINE_RECHECKED，不能排队或执行回退。canExecute/databaseCompatibilityProven/incidentRecoveryAuthorized始终false，executionImplemented=false。

回退采集批已由[PR #3000](https://github.com/sanqin888/sanqinMVP/pull/3000) 最终head `ee12e4f1bb69c4cdee31e97ae7e6b1763bc0fd85` 经 [CI #7686](https://github.com/sanqin888/sanqinMVP/actions/runs/40532730955) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各399、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `05c65d07f2ee059cdaf012378075e34f021ec747`。其原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

原task→collector/plan/store、collector→plan/release/store方向保持；原SQL blob校验循环按参数提取后AST等价，无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。新增18项模型测试未运行，仅静态检查；前向/SQL执行主体和持久schema未改，17+Manifest/250/300保持。本批未接回退停写、对象创建/启动、唯一rolled-back提交与清标记，也无异步回退任务或事故恢复入口。复核结果不保存批准文件/新job，不是可重用执行票据；未来执行仍须在同一锁内重核并保留原计划与数据库真实历史，不可伪装前向计划、执行反向SQL或调用旧rollback --execute。下一步接原维护主线的受控回退阶段，再完成九helper/三drop-in统一验真、固定17+Manifest正式Bundle过渡、Mac薄入口及真实隔离故障/恢复/连续双发布验收。三组研究继续暂停、不取消；无依赖/业务schema/迁移文件、生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MERGED_DEV / SOURCE_CI_VERIFIED / NOT_INSTALLED。**原collector新增prepare-rollback [--save] [--cached-only]和show-rollback <plan-id>，只从唯一state的previous确定目标，不接受任意SHA。重核17+Manifest/配置/state原字节、准确历史proof/两运行文件、当前与目标实际digest及各自API SQL/Git树、当前history/DB身份/真实挂载/备份；结束前重读关键基线，任一变化阻断。当前应用可不健康/已退出，但对象身份/镜像/挂载仍须证明，DB必须运行且是原固定卷；维护记录/PENDING仍拒绝。只输出兼容审阅摘要，canExecute保持false。 原collector→plan/store/release及store→plan方向保持，无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

回退审阅批已由[PR #2999](https://github.com/sanqin888/sanqinMVP/pull/2999) 最终head `ca5993f258faafe7cbca85429ab7768073ef1753` 经 [CI #7684](https://github.com/sanqin888/sanqinMVP/actions/runs/40527848453) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各382、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `17416da3333a34dc19defcbefcfc4a6f242f56e5`。其原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

本批仍无回退确认/提交/执行、自动恢复/反向SQL或旧rollback --execute调用；事故state/维护证据不得借prepare-rollback绕过，查询计划不是准许重放。下一步独立准确兼容确认及回退任务接线，再完成九helper/三drop-in统一验真、固定17+Manifest正式Bundle过渡、Mac薄入口与真实隔离故障/恢复/连续更新验收。release_contract/controller等受保护源改动不能直接覆盖现役文件或手改hash，250/300旧guard保持；三组研究继续暂停、不取消，无业务schema/迁移文件/依赖/生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：ROLLBACK_REVIEW_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**在原release_contract/plan内补受控回退审阅门禁，无新helper或执行入口。准确历史目标校验复用seal/目标最新main CI/publication与同一祖先检查，要求目标是current的主线祖先，不发现latest，也不以当前应用健康或当前CI重跑失败替代历史目标证明。纯审阅计划绑定唯一发布state原始字节/哈希、current与准确previous、备份/环境/运行合同、当前完整SQL/history及旧镜像SQL清单；列明额外已应用迁移，兼容批准摘要仅绑定本次审阅范围，canExecute与databaseCompatibilityProven始终false。 审阅确认原release_contract纯来源校验与plan纯结构校验归属不变；无新增helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

完整SQL任务批已由[PR #2998](https://github.com/sanqin888/sanqinMVP/pull/2998) 最终head `af11fd4d3374ef180c5fbdc9f8d5e55abc6c7344` 经 [CI #7682](https://github.com/sanqin888/sanqinMVP/actions/runs/40526376795) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各365、Runtime1080、准确CPython3.12.15回归412），合并dev `2d1aed320f59716ee233d7f5f79b37dd80a57095`。首次CI #7681发现测试重复保存原不可变计划、停止顺序断言包含freeze命令，仅af11fd4d修正夹具时间及收尾停止后缀；生产逻辑/拒绝覆盖门禁不变。其原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

本批未新增回退collector/计划保存/CLI/提交、确认或应用切换，不调用旧rollback --execute，不处理PENDING/INCIDENT恢复，不执行SQL/down migration、旧盘恢复或清维护标记。下一步将实际state/旧镜像与当前SQL/source树/runtime/DB/备份采集、保存与准确兼容确认接入同一受控回退主线，再统一安装/Mac入口及真实隔离故障/恢复/连续更新验收。九helper/三drop-in数量不变；本批release_contract.py属于固定17成员，后续必须随controller等变更走正式17+Manifest Bundle验真过渡，不能仅投递辅助件、手改hash或覆盖现役文件。三组研究继续暂停、不取消，无业务schema/迁移文件/依赖/生产Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：SQL_TASK_CONNECTED_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**同一release_task的submit/run/cleanup接收独立准确--approve-sql摘要；提交与停写前都用原计划校验，pending SQL缺失/错摘要、布尔或无迁移却附批准均拒绝。管理器ExecStart/ExecStopPost同时绑定planId与批准参数，PID/cgroup/固定unit校验保持。run持同一job锁/计划锁/维护目录FD完成freeze→迁移create/register→start/wait/history→原应用交接，仅前一阶段调用已知成功才继续；无新批准文件、发布状态或helper。 审阅确认task仍只编排原guard/migration/starter/finalizer，提取两个锁内主体未新增helper/导入方向/环/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

迁移后应用交接批已由[PR #2997](https://github.com/sanqin888/sanqinMVP/pull/2997) 最终head `96d6a3221d6742a6dda0ee9fbe1a8872ec870ffd` 经 [CI #7679](https://github.com/sanqin888/sanqinMVP/actions/runs/40523115618) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各347、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `3cb66317b49a2cdfdd8e97e6a9b21210369e4035`。其LOCAL/未运行记录是原审阅时点，仍未安装/隔离验收。

本批只完成完整SQL任务源码接线，不宣称第二批或最小执行器交付完成。下一步复审并补齐受控兼容镜像回退、统一验真打包/安装与Mac薄入口、实际系统Python/Compose/systemd及依赖验证；统一真实隔离采集、连续双发布、SSH断线/SIGKILL/socket/daemon/VM重启、工具交付中断及恢复演练后，才能申请生产过渡与准确main发布。九helper/三drop-in需统一版本交付，原controller源码仍须正式17+Manifest Bundle过渡；不覆盖现役文件、不手改hash或放宽250/300旧guard。三组研究继续暂停、不取消，无依赖/业务schema/迁移文件/生产目录、Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：POST_MIGRATION_HANDOFF_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**同一task新增内部handoff_migrated_release，持原job/计划锁和维护目录FD，独立核同一SQL批准后，复用原create/register→start/readiness→finalize锁内主体。原计划字节/planId不变；迁移后history按原历史+准确批准pending的applied差量验证，不清空pending或伪造无迁移计划。v3/MIGRATION_VERIFIED仅可前进到保留migration与candidate两组准确对象的v4创建意图；后续原阶段/唯一ACTIVE/准确restart策略/最终清标记继续使用同一实现，迁移容器保持退出、restart=no且不删除。 task复用既有starter配置适配，guard→migration_container方向不变；无新helper/反向导入/12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

迁移执行批已由[PR #2996](https://github.com/sanqin888/sanqinMVP/pull/2996) 最终head `9da4771dbc7f7f2768b9d8a932471ab1a218ce5b` 经 [CI #7677](https://github.com/sanqin888/sanqinMVP/actions/runs/40514962099) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各331、Runtime1080、准确CPython3.12.15回归412），合并dev `e013287898a88dba7af375f9dc96279055b8f550`。首次CI #7676发现持久转换表遗漏新阶段，修复提交9da4771d仅补REGISTERED→STARTING_MIGRATION→MIGRATION_VERIFIED与事故转换，保留原不可变字段检查；不是放宽门禁。原LOCAL/未运行是原审阅时点，仍未安装/隔离验收。

尚未把SQL批准/冻结/迁移创建/执行/本次交接串入同一systemd提交主线，原submit/run继续拒绝pending SQL，本内部函数没有CLI。必须仅在前一迁移执行调用已知成功的同一任务中使用；读取到VERIFIED记录不是从持久结果未知/事故恢复或续跑的许可。下一步统一SQL任务参数、阶段间锁及整体超时/StopPost，再补受控回退、固定交付/安装与Mac入口、真实隔离故障/连续双发布/恢复和生产过渡。九helper件数与17+Manifest/250/300旧guard不变，原controller正式Bundle交付仍待完成。三组研究暂停、不取消；无依赖/业务schema/迁移文件/生产目录、Docker/systemd/SQL/AWS操作。

**2026-10-27 当前进度：MIGRATION_EXECUTE_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**同一task新增内部execute_registered_migration及锁内主体，原job/计划锁和维护目录FD贯穿批准/时效、唯一PENDING与旧.env、Manifest/运行合同/展开配置、DB/history/备份/准确来源/缓存API digest与SQL inventory重核。只从同一v3/MIGRATION_REGISTERED进入；先耐久STARTING_MIGRATION再start已保存ID并wait，阶段monotonic预算900s（含重核与等待，start至多30s）。wait返回0还须确认同一对象exited/ExitCode=0、无OOM/Dead/Error/重启，以及数据库历史准确增加本计划有序pending对应的applied行、保留原历史含rolled-back行与重复数量，无额外SQL或失败项。复核完成写MIGRATION_VERIFIED，仍保留PENDING/维护标记/原策略禁止重启；不是ACTIVE或恢复许可。 已审阅task→原starter/guard→migration_container依赖方向，无新增导入边/环/12上下文owner/SCC/债务/scanner基线变化，未运行scanner。

迁移只创建批已由[PR #2995](https://github.com/sanqin888/sanqinMVP/pull/2995) 最终head `b22b4ba0ad66d1eed2f798c02504048d5686e9a6` 经 [CI #7674](https://github.com/sanqin888/sanqinMVP/actions/runs/40512651573) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各315、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `49e1d65705119386b21c79c144bdf30d8c078ed8`。提交前修正Compose美元转义实现为两个美元符号，原回归用例随本head通过。其原LOCAL/未运行描述是原审阅时点，仍未安装/隔离验收。

本批未接submit/run的SQL批准参数或完整异步SQL主线；原CLI仍拒绝pending SQL。后续须在同一批准/维护证据下接迁移后的应用create/start/finalize（实际history已变化，不能伪造原计划或删除SQL拒绝条件），再补受控回退、统一安装/Mac入口、真实隔离中断/恢复与连续双发布验收。九helper件数不变，无新执行器/批准数据库/current权威；17+Manifest/250/300旧guard保持，原controller正式Bundle交付仍待完成。业务schema/迁移/依赖/生产目录和unit不变；三组研究暂停、不取消，未执行生产Docker/systemd/SQL/AWS。

**2026-10-27 当前进度：MIGRATION_CREATE_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**原task新增内部prepare_migration_container，持原job/计划锁和维护目录FD贯穿重核、迁移意图、唯一PENDING、只创建、DB/history复核和准确ID登记。锁内重核准确SQL批准、计划时效/原配置/Manifest/运行合同、历史/备份/候选证明/缓存API digest及镜像SQL清单；配置只含一个迁移服务与已有external网络，DATABASE_URL通过原有界私有stdin传入并转义Compose美元符号，不转发JWT等API秘密。固定create --no-build --pull never、180s，不start/SQL/ACTIVE/改.env；未知保留意图/PENDING且禁止重跑。 迁移登记批已由[PR #2994](https://github.com/sanqin888/sanqinMVP/pull/2994) 最终head `531d95036dc55d735ae8a92598cabeaf8b88d1ab` 经 [CI #7672](https://github.com/sanqin888/sanqinMVP/actions/runs/40507815863) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各306、Runtime1080、准确CPython3.12.15回归412），无修复，合并dev `0224e0eb7bfba9b762d5098a0da673fa63d81eb2`。原本地未运行/未提交仅为原审阅时点；仍未安装/隔离验收。 task→guard/migration_container依赖方向不变；无新helper/导入环/上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

**2026-10-27 当前进度：MIGRATION_REGISTRATION_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**原guard新增内部begin_migration_creation/register_created_migration，无CLI或任务调用。原FROZEN计划/attempt及独立SQL批准匹配、原writer已停/门禁/备份状态核验后，先将同一维护标记升级v3/MIGRATION_CREATING，容器身份暂空；只允许登记created、restart=no、非auto-remove、无挂载/非privileged、固定网络/名称/命令、准确计划标签/API digest与实际image ID/revision的平台对象。登记后MIGRATION_REGISTERED，不start或执行SQL。事故收尾先处理登记迁移ID再处理原writer；空身份/缺失/额外对象保持FENCE_UNCONFIRMED，不猜ID、不重放或清标记。 SQL审阅批已由[PR #2993](https://github.com/sanqin888/sanqinMVP/pull/2993) 最终head `2d76d1da35ee98bee6183961816622e837a7ac6e` 经 [CI #7670](https://github.com/sanqin888/sanqinMVP/actions/runs/40504787295) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各297、Runtime1080、准确CPython3.12.15回归412），合并dev `afbd7c515e15603d5eff8b588c4f27561a98a578`。首次CI #7669因GitHub blob测试替身未接受token关键字导致CLI成功用例失败，仅补**kwargs后通过，生产逻辑/门禁不变。原LOCAL/未运行是原审阅时点，不等于已安装/隔离验收。 新增单向guard→migration_container→collector/plan/release；无上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

**2026-10-27 当前进度：SQL_REVIEW_BINDING_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**在原plan/collector补准确待执行SQL审阅与批准范围绑定，不新增helper、批准数据库或版本权威。plan.sql_review给出planId/目标/API digest/有序原始SQL元数据及域分离approvalSha256；assert_sql_approval只核独立传入的准确摘要，缺失/布尔/planId/错摘要拒绝，无pending只接受None。原prepare/show摘要新增sqlReview，show-sql按计划gitBlobSha读取固定SanQ GitHub blob，核size/base64/原字节SHA-256和Git blob SHA-1后展示UTF-8原文与准确commit来源；所有SQL核完且完整JSON不超过4MiB才输出。canExecute/sqlSafetyAssessed始终false，摘要不是授权凭证/安全判定，不写批准文件或执行SQL。 无迁移任务贯通已由[PR #2992](https://github.com/sanqin888/sanqinMVP/pull/2992) 最终head `1f9b424056db494930edfa73f7ed950ba70b4607` 经 [CI #7667](https://github.com/sanqin888/sanqinMVP/actions/runs/40501959449) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各284、Runtime1080、准确CPython3.12.15回归412），合并dev `73a8a162325e1dfcba10515541a00837ed8a9937`。首次CI #7666中SQL拒绝测试重复保存原fixture计划而报错，仅把该测试createdAt改成独立时间戳，同分支追加 `1f9b4240` 修复；生产逻辑/门禁未改。原本地未运行/未提交为审阅时点，不代表隔离或生产已通过。 已审阅：无新增导入环、12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

**2026-10-27 当前进度：NO_SQL_TASK_CONNECTED_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**原release_task已接入同一无迁移计划的freeze→create/register→start/readiness→finalize；同一job锁/计划资源锁/维护目录FD贯穿阶段交接，四阶段主体提取为原入口与任务共同使用的内部函数，AST对照确认主体逻辑不变，不复制第二套发布器。执行/排队前拒绝pending SQL和目标等于当前版本；CLI提交确认改为--confirm-release，原--confirm-maintenance不再接受，unit前缀改为sanq-release-apply-，无已安装消费者。仅最终原finalize清标记已知完成返回ACTIVE；保留未知/事故语义。 连续更新修正已由[PR #2991](https://github.com/sanqin888/sanqinMVP/pull/2991) 最终head `f37426a7088be8ff7e189d0995617be5281012ce` 经 [CI #7664](https://github.com/sanqin888/sanqinMVP/actions/runs/40498211632) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各271、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `15fcbdcf1af0adbd32f48875e76073a918c89523`。此前本地未运行/未推送为原审阅时点；仍未安装/隔离验收。 依赖方向保持task→guard/starter/finalizer与原job/plan/store/collector，新增time仅标准库；无12上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

**2026-10-27 当前进度：CONSECUTIVE_UPDATE_FIX_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**修正首次digest候选成功交接后，下一次维护仍只识别SHA标签的问题。原guard._inspect保留固定仓库/角色/完整ID及显式候选引用的精确检查；旧writer若声明digest，逐次以实际image ID核linux/amd64、RepoDigests和目标revision。入维护前再与准确已封存release的SHA标签或digest二选一对齐；后续停写/登记/启动/交接/事故收尾通过同一检查并核原保存image ID，无新marker字段、发布权威或恢复入口。新增7项离线测试方法未运行，其中一项从真实阶段代码完成第一次交接，再对同一digest容器进入下一计划的freeze与创建意图；Docker/采集/GitHub为替身，尚未完成真实连续两次发布验收。 联合状态批已由[PR #2990](https://github.com/sanqin888/sanqinMVP/pull/2990) 最终head `9737d0e338719cfbbb1017c2c3fc93615ddd6f87` 经 [CI #7662](https://github.com/sanqin888/sanqinMVP/actions/runs/40443398580) SUCCESS（4成功/6范围跳过，默认Python/CPython3.10下Release各264、Runtime1080、准确CPython3.12.15回归412），无修复，合并dev `efc0afebe595a760471f561012ae320e431da913`。其原LOCAL/未运行为审阅时点，仍未安装或现场验收。 已审阅：无新增导入、上下文owner/SCC/债务/scanner基线变化，未重跑scanner。

**2026-10-26 当前进度：JOINT_STATUS_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**成功交接已由PR #2989 / CI #7660合并dev `3391cf495dd9bbb4d56d2ae46648d75c6e2f44b1`。本批在原release_task.status内增加联合只读观察：同一job/计划锁内读取原计划、唯一发布状态与维护记录；有维护记录即保留未完结语义，无marker且准确目标ACTIVE才核安装合同、环境/状态一致、实际三writer/image digest/健康/角色列表/bind及DB，并重读关键观察拒绝漂移。返回TARGET_RUNNING_OBSERVED也固定operationSuccessProven=false/canExecute=false；它不是clear耐久回执、原策略恢复证明、最新GitHub证明、SQL兼容证明或重试/恢复许可。无新helper、常驻服务、发布状态、包依赖/业务迁移或生产操作；三组研究继续暂停。

**2026-10-26 最小执行器第二批续作：SUCCESS_HANDOFF_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批启动由[PR #2988](https://github.com/sanqin888/sanqinMVP/pull/2988) 最终head `6ca86a55d1aadef814f37d97d9f999212f55608f` 经 [CI #7658](https://github.com/sanqin888/sanqinMVP/actions/runs/40427556642) SUCCESS（4成功/6范围跳过，默认Python及CPython3.10.22下Release各234、Runtime1080、准确CPython3.12.15回归412），合并dev `d87c98b50582fc2ff58165921926433d4710776b`，首次CI #7657仅补测试COMPOSE路径后通过。本批新增内部finalize_candidates→starter/guard/job/store/plan/collector/release及既有controller，task增加→finalizer，guard不反向导入；starter只增期望策略参数，不新增环或发布权威。八helper+原三drop-in待统一验真安装，固定17成员不增。v2兼容扩充FINALIZING/HANDOFF_COMMITTED，完整ID/原策略不变；唯一state记录目标版本，维护标记存在时仍是未完结交接/事故，末尾clear未知可能已完成，不伪造PENDING或回退。21项临时文件/观察替身离线方法未运行，仅AST/保留方法名/静态名字/差异/引用审阅；无12上下文owner/SCC/债务/scanner基线、包依赖/CI/Prisma/业务迁移/17成员或旧guard变化，未重跑scanner。见[成功交接与终结未知](Runtime最小更新执行器实现方案.md)。异步贯通/联合status/准确SQL/回退及隔离/安装/真实发布仍OPEN，无生产执行，三组研究暂停保留。

**2026-10-26 最小执行器第二批续作：START_READINESS_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批create-only由[PR #2987](https://github.com/sanqin888/sanqinMVP/pull/2987) 最终head `fb9949e54db8de90f7464fc43585187d1bd8b52e` 经 [CI #7655](https://github.com/sanqin888/sanqinMVP/actions/runs/40419873594) SUCCESS（4成功/6范围跳过，默认Python及CPython3.10.22下Release各217、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `067521149fd9104303f09d4c057b4277a489a2cd`。新增内部start_candidates→guard/job/store/plan/collector/release_contract及运行时既有controller，task增加→start_candidates，guard不反向导入starter，无新增环或第二发布权威。七helper+三drop-in须第三批统一验真安装；本模块不进17 Bundle，不接CLI/异步执行入口。v2维护记录严格扩充STARTING_CANDIDATES/CANDIDATES_READY，完整三ID不可替换；事故处理仅抽取原共享锁内实现，pending/current/previous仍由原state独占。17项离线方法未运行，仅AST/保留方法名/静态名字/差异/引用审阅；无12上下文owner/SCC/债务/scanner基线、包依赖/CI/Prisma/业务迁移或17成员/旧guard变化，未重跑scanner。见[启动/就绪及剩余交接](Runtime最小更新执行器实现方案.md)。READY不是ACTIVE，启动已可能写业务，失败停保存ID/未知保留FENCE；最终写入未知不重写。任务贯通/ACTIVE/策略清标记/准确SQL及现场/安装仍OPEN，无生产执行，三组研究暂停保留。

**2026-10-26 最小执行器第二批续作：CREATE_CANDIDATES_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批创建意图由[PR #2986](https://github.com/sanqin888/sanqinMVP/pull/2986) 最终head `1d5d19a12a7fa3abdcf902a7464c753c513c0a85` 经 [CI #7653](https://github.com/sanqin888/sanqinMVP/actions/runs/40400151439) SUCCESS（4成功/6范围跳过，默认Python及CPython3.10.22下Release各203、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `d133e92eef9f76faeb8af8f1272e84eafaf02152`。本批guard内新增无迁移只create/登记编排，提取原begin/register同实现的锁内函数；复用job锁+plan资源锁贯穿重核/意图/PENDING/create/核验/登记，无第二发布权威。collector新增有界私有stdin，deploy_release新增唯一state的耐久PENDING方法，task只补必要API检查；guard→既有controller的运行时依赖方向不变，无反向导入/新环或新helper。14项离线方法未运行，仅AST/保留方法名/差异/引用静态审阅；12上下文owner/SCC/债务/scanner基线、依赖包/CI/Prisma/业务迁移不变，未重跑scanner。本批更改17成员中deploy_release源码，固定成员集合/Manifest/250/300规则不变，须新正式Bundle验真安装；无现役文件覆写或生产动作。见[创建路径/未完成交接](Runtime最小更新执行器实现方案.md)。start/ACTIVE/策略与维护标记交接、准确SQL及现场/安装仍OPEN，三组研究暂停保留。

**2026-10-26 最小执行器第二批续作：CREATION_INTENT_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批候选登记由[PR #2985](https://github.com/sanqin888/sanqinMVP/pull/2985) 最终head `2e95f410d003cde732369104e57a3605e0653751` 经 [CI #7651](https://github.com/sanqin888/sanqinMVP/actions/runs/40398932645) SUCCESS（4成功/6范围跳过，默认Python及CPython3.10.22下Release各191、Runtime1080、准确CPython3.12.15回归412），合并dev `830c41a36e06d2dd8a9756ae60f5cf3d6f2cf7d9`；CI #7650测试夹具分类错误仅修测试后通过。本批在原guard内新增创建前意图并接原登记入口，同一marker v2新增CREATING_CANDIDATES/空ID语义，无新helper或依赖边；task仅补一致API检查。复用原job锁/plan/store，不新增发布权威、数据库、兼容双写或跨上下文导入。12项离线方法及原fixture接线未运行，仅AST/保留方法名/差异/引用静态审阅；无owner/环/SCC/债务/scanner基线、依赖包/CI/Prisma/迁移/17 Bundle/旧发布入口变化，未重跑scanner。见[创建意图和执行缺口](Runtime最小更新执行器实现方案.md)。实际create/贯穿执行锁/SQL批准/ACTIVE及现场故障/安装仍OPEN，无生产Docker/systemd/SQL/AWS动作，三组研究暂停保留。以下LOCAL/未运行均为各前批原审阅时点，当前交付以上述PR证据为准。

**2026-10-26 最小执行器第二批续作：CANDIDATE_WRITERS_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批独立任务由[PR #2984](https://github.com/sanqin888/sanqinMVP/pull/2984) 最终head `cb7242bb0af4c8d06c093642a81e2df6844447ad` 经 [CI #7648](https://github.com/sanqin888/sanqinMVP/actions/runs/40395107992) SUCCESS（4成功/6范围跳过，默认Python和CPython3.10.22下Release各175、Runtime1080、准确CPython3.12.15回归412），无CI修复，合并dev `fabaa9a0f532528f02381896860aeaf8906b03bf`。本批在原guard内补候选登记/读回与同记录v2收尾，复用plan原件和collector镜像校验，无新文件依赖边或反向导入；release_task仅加必要helper API检查和六ID收尾900s预算。v1可读、FROZEN一次升级v2/CANDIDATES_REGISTERED，登记候选不可替换/降级，无已安装消费者/兼容双写；不是第二个current/previous权威。16项离线测试已编写未运行，仅AST/保留方法名/差异/引用静态审阅，未改12上下文owner/环/SCC/债务/scanner基线、依赖包/CI/Prisma/迁移/17 Bundle/旧发布入口，未重跑scanner。见[当前候选登记及剩余接线](Runtime最小更新执行器实现方案.md)。没有生产Docker/systemd/SQL/AWS动作；create/apply/SQL授权/ACTIVE及现场故障/安装仍OPEN，三组研究暂停保留。以下LOCAL/未运行为各前批原审阅时点，独立任务实际交付以上述PR证据为准。

**2026-10-26 最小执行器第二批续作：TRANSIENT_TASK_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批PR #2983最终head b94f1f9d / [CI #7646](https://github.com/sanqin888/sanqinMVP/actions/runs/40387127782) SUCCESS（4成功/6范围跳过，默认/3.10.22 Release各154、Runtime1080、准确3.12.15回归412）合并dev0d16673a；初次CI helper覆盖unittest.run只在原分支改名修复。新增release_task→guard/job/store/plan/collector单向边；guard新增同计划异常停写确认，store共享是否存在维护证据的FD检查，job使用该检查并仅向收尾开放有界锁等待，不反向导入guard造成环。未复制发布控制器或current/previous权威，也不新建任务数据库/控制服务器；维护记录和systemd/journal只承担原任务/事故观察。见[独立任务/收尾当前边界](Runtime最小更新执行器实现方案.md)。普通兼容新增，无安装消费者/兼容双写或收缩；marker v1增加一种INCIDENT固定原因，原数据仍可读，禁止据成功收尾自动营业。21项离线测试已编写未运行，仅AST/保留方法名/导入/差异/引用静态审阅，未改跨上下文owner/环/SCC/债务/scanner基线、包依赖/CI/Prisma/迁移/17 Bundle，未重跑scanner或生产测试。实际PID1/断线/SIGKILL/启动及apply等验收仍OPEN，三组研究暂停保留。

**2026-10-26 最小执行器第二批续作：MAINTENANCE_GUARD_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批PR #2982最终head00bfc519 / [CI #7643](https://github.com/sanqin888/sanqinMVP/actions/runs/40381159117) SUCCESS（4成功/6范围跳过，默认/3.10.22 Release各134、Runtime1080、准确3.12.15回归412）合并dev1fa7bb21。本批新增maintenance_guard及三份systemd drop-in源码模板，Runtime/Ops内guard→job/collector/store/plan/release_contract单向边，deploy_release仅运行时复用固定路径/参数；旧发布控制器不反向接入guard，无新增环、重复发布器或current/previous权威。见[维护准备与冷启动边界](Runtime最小更新执行器实现方案.md)。普通兼容新增、无已安装消费者或兼容双写/收缩；新marker仅保存维护前观察/原策略及ARMED/FROZEN/INCIDENT，不是业务发布状态。20项离线测试已编写未运行，仅AST/差异/引用/模板静态审阅；未改变跨上下文owner/SCC/债务/scanner基线、依赖包/CI/Prisma/迁移/17 Bundle，未重跑scanner。未安装/运行unit、停写、SQL/AWS或生产操作，SIGKILL/执行/隔离门禁仍OPEN，三组研究暂停保留。以下历史时点不否定前批已合并事实。

**2026-10-26 最小执行器第二批起步：JOB_PRECHECK_LOCAL / TESTS_NOT_RUN / NOT_INSTALLED。**前批PR #2981最终head e584be77，经 [CI #7641](https://github.com/sanqin888/sanqinMVP/actions/runs/40377187532) 10/10 SUCCESS（默认/3.10.22 Release各111、Runtime1080、准确3.12.15回归412）合并dev2b8677c6。新增release_job只读预检任务：Runtime/Ops内job→collector/store/plan单向边，collector新增可选缓存只验边界，store私有目录FD检查复用于固定jobs目录；不反向导入job、不复制发布控制器/发布状态权威。见[当前任务源码和验收缺口](Runtime最小更新执行器实现方案.md)。新记录只含plan-id/attempt/观察阶段/时间/固定错误码，始终canExecute=false；未安装，无既有独立消费者，按普通兼容新增处理，不新增兼容双写或迁移路径。23项离线测试已编写未运行，源码仅静态AST/差异/导入/引用审阅；本批无跨上下文owner/环/SCC/债务/scanner基线、依赖包/CI/Prisma/迁移/17 Bundle变化，未重跑scanner/测试。第一批现场缺口和第二批执行门禁继续OPEN，三组研究暂停保留。以下历史状态不代表当前未合并前批。

**2026-10-26 最小执行器第一批续作：COLLECTOR_IMPLEMENTED_LOCAL / TESTS_NOT_RUN / BATCH1_OPEN / NOT_INSTALLED。**基于已合并 PR #2980 最终 head8da41649 / [CI #7639](https://github.com/sanqin888/sanqinMVP/actions/runs/40370911563) SUCCESS（Release69/Runtime1080/准确3.12.15回归412）后的 dev7bb83d20，新增采集/私有存储两个 helper，复用既有纯计划/发布合同和唯一发布控制器。仅 Runtime/Ops 内新增 collector→plan/store/release_contract/deploy_release、store→plan/release_contract 的单向边；controller 不反向导入 collector，没有第二份发布权威。源码及边界见[真实采集实现记录](Runtime最小更新执行器实现方案.md)。普通兼容新增，计划v1字段不变，尚无已安装消费者或兼容双写/收缩；未改跨上下文导入/owner/SCC/债务/scanner基线/依赖包/Prisma/迁移/17 Bundle。新增42项离线测试及条件化3.10 Release回归入口，原CI不禁用；仅静态审阅，未运行测试/scanner/CI或生产命令。第一批仍OPEN，三组研究暂停保留。以下为前批历史时点。

**2026-10-26 源码 CI 记录：SOURCE_CI_VERIFIED / BATCH1_OPEN / NOT_INSTALLED。**[PR #2980](https://github.com/sanqin888/sanqinMVP/pull/2980) 源码 head `c26c643cd7fd309e28a3d6cff9cf70a8b769178a` 经 [CI #7638](https://github.com/sanqin888/sanqinMVP/actions/runs/40370375474) SUCCESS：ops job121739276109 实际 Release69（含本批24）/Runtime1080/准确CPython3.12.15回归412全部通过，4作业成功、6按范围跳过，无源码修复。本续记仅补证据；最终head检查/合并以PR事件为准，不从CI推出3.10运行兼容或生产就绪。下文 TESTS_NOT_RUN/未推送是原本地审阅时点，真实采集/CLI保存仍未完成，三组研究继续暂停保留。

**2026-10-26 最小执行器第一阶段起步（SOURCE_CONTRACT_LOCAL / BATCH1_OPEN）：**基于方案PR #2979最终head ef63d474/CI #7636（docs-only）合并devbd9f254e，现有 release_contract 新增 exact 候选只读核验，新增纯 deployment_plan 模块及24项聚焦测试，见[实现状态/剩余采集接线](Runtime最小更新执行器实现方案.md)。固定原字节/plan-id、运行对象/SQL清单与历史/备份/环境一致性，不接旧执行入口，不更改原guard/17 Bundle或持久发布权威。新增边为 Runtime/Ops 内的计划模块→发布合同，未增加跨上下文导入、环/SCC、owner/债务或scanner基线变化，无新增兼容读写/外部迁移；未重跑scanner/项目测试。本地仅AST与差异审阅，无源码CI/主机/云/生产操作，三组研究继续暂停、不取消。

**2026-10-26 最小更新执行器实现方案（PLAN_DOCUMENTED_LOCAL）：**前置优先级文档 PR #2978 已由最终 head d2a739ec / CI #7633 SUCCESS（docs-only 1 成功/9 按范围跳过）合并 dev343fefc7。本批仅新增[范围/流程/四批/完结方案](Runtime最小更新执行器实现方案.md)，拟复用现有单一发布器、固定计划、机内一次性任务与本地失败保护，列出 installer/Mac 薄入口的后续明确边界；没有创建拟定源码/unit 或安装目录。C1/CPython/R2 三组研究继续暂停、不取消；Runtime/Ops owner、12 上下文依赖/SCC/债务/scanner基线、兼容读写与17 Bundle均无变化。本批未运行项目测试/scanner/新CI，无主机/云/生产操作，方案未推送。

**2026-10-26 Runtime 实施顺序调整（DOCUMENTED_LOCAL）：**按用户决定，先完成[最小更新执行器与暂停恢复计划](Runtime最小更新执行器与暂停恢复计划.md)并恢复单人 MacBook/SSH 的正常镜像发布；C1 来源/输入固定/受保护加载、自建 CPython 3.12.15/完整依赖证明、R2 离机 CAS/CA/CRL/Enrollment/可信时间/跨克隆防护均暂停、不取消，恢复正常更新后重核最新基线再继续。保留已合并 F4-B13（PR #2977 / dev29004f5b）及全部证据；不补造 CI/现场结果，不取消原 OPEN/DENY。仅调整 Runtime/Ops owner 内的计划/前置依赖说明，未改源码、跨上下文导入、12 上下文所有权、SCC、债务计数、scanner baseline、兼容读写或 17 Bundle；依赖图与基线无变化，未重跑 scanner/测试。

**2026-10-26 F4-B13：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / HELD_READONLY_REVIEW_ONLY / C1_OPEN。** 基于dev61bb0e48（F4-B12 PR #2976经CI #7629 docs-only成功，无修复），新增[保持安装只读检查作用域](Runtime更新-C1-P10-F4B13保持安装只读检查作用域.md)：F2/F3有限成员和固定祖先FD保持至consumer退出，显式重检原bytes/元数据/路径边；深副本非授权报告、scope失效/原进程线程约束。旧公开报告接口复用单一实现，B3两处私有三元组解包原子更新；异常/中断保留原因，正常关闭或退出复核失败传播。新增22项测试，5份Python仅静态AST/生命周期/差异审阅，未执行项目测试/新CI。5文档同步及B12结果就地归档，无全局锁/消费/Flow或loader扩展，无owner/依赖图/债务/scanner基线、包依赖/迁移、R2/root/VM/云/生产变化；未推送。

**2026-10-26 F4-B12：MERGED_DEV / CI_VERIFIED_DOCS / CONTRACT_AUDIT_COMPLETE / REAL_ADMISSION_NOT_IMPLEMENTED / C1_OPEN。** [PR #2976](https://github.com/sanqin888/sanqinMVP/pull/2976) 最终head08bcca56c18564b6af85f806869a9cff387f5d96经 [CI #7629](https://github.com/sanqin888/sanqinMVP/actions/runs/40340308379) 成功，docs-only 1成功/9按范围跳过，无修复；合并dev61bb0e484f0748646ac5740bb2d69d31c85b07e4。五份文档明确[检查至消费持有期与锁合同](Runtime更新-C1-P10-F4B12检查至消费持有期与锁合同.md)：F2/F3返回前关闭FD、消费独立取锁；一次锁/动作前重检及HANDOFF交接，旧.handoff.lock与normal-update.lock不同，发布检查8个新增项目依赖及sys.path副作用仍阻止直接扩loader。完整保留R2 #2975，归档B11实际CI；无源码/依赖/迁移、owner/依赖图/债务/scanner基线或生产变化，未运行新Runtime测试。

**2026-10-26 F4-B11：MERGED_DEV / CI_VERIFIED_OFFLINE / HELD_WRITER_ASSEMBLY_ONLY / C1_OPEN。** [PR #2974](https://github.com/sanqin888/sanqinMVP/pull/2974) 最终 head4485d9fdcec7663faca4f8fd30824378933d233f 基于 dev4f16dd27，经 [CI #7625](https://github.com/sanqin888/sanqinMVP/actions/runs/40329893226) 成功合并003daa21dc0795ec092cac20502e0d9c2918f7aa；ops job121596298756 实际 Release45、Runtime1058、准确CPython3.12.15回归390通过，含16新增测试。首次CI #7624的3项错误为0400测试材料直接覆盖在普通用户下失败，仅修正准备流程后恢复0400，生产实现不变。旧PR #2973关闭未合并，完整保留R2 #2972文档。本批[受保护writer候选作用域](Runtime更新-C1-P10-F4B11受保护writer候选作用域.md)固定三批准文件/独立双pin、原进程匹配、源码祖先/文件FD与私有模块scope至consumer退出；仅装配，无消费/Flow/实际效果许可。5文档同步，无owner/依赖图/债务/scanner基线、依赖/迁移或生产变化。

**2026-10-26 F4-B10：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / WRITER_ASSEMBLY_ONLY / C1_OPEN。** F4-B9 PR #2970经CI #7618（docs-only，1成功/9跳过）合并7516529d，无修复。本批新增[writer有限来源加载](Runtime更新-C1-P10-F4B10-writer有限来源加载.md)及16项测试：固定8项目模块+不执行bootstrap、精确原bytes清单/双pin、私有writer命名空间、有限受信stdlib、同组核心重解析；无文件/消费/Flow效果。旧三模块API与选择不变，仅抽取私有引擎。5文档同步，Runtime/Ops单向边，无owner/依赖图/债务/scanner基线、九源CLI/v1输入/17 Bundle、依赖/迁移或生产变化；仅静态AST/差异审阅，未运行新测试/CI、未推送。

**2026-10-26 F4-B9：COMPOSITION_AUDIT_COMPLETE_LOCAL / REAL_ADMISSION_NOT_IMPLEMENTED / C1_OPEN。** F4-B8 PR #2969经CI #7616成功合并77bf55dd，Runtime1026/Release45/准确3.12.15回归358通过，含16新增测试，无修复。本批[可信组合与终结前置审阅](Runtime更新-C1-P10-F4B9可信组合与终结前置审阅.md)核对九源bootstrap/三模块loader及7个组件实际blob/直接导入，明确源码/输入/同组类型/FD/锁全生命周期缺口。下一源码转向有限受保护来源集合与加载接线，不扩writer为自报终结器；R2真实终态和效果闭包仍缺。5文档同步，无新源码/schema/依赖/迁移、owner/依赖图/债务/scanner基线或root/VM/云/生产变化，未运行新测试/CI、未推送。

**2026-10-26 F4-B8：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / LOCAL_CONSUMPTION_ONLY / C1_OPEN。** F4-B7 PR #2968经CI #7614（docs-only，1成功/9跳过）合并707749fd，无修复。本批新增[受限v2 writer](Runtime更新-C1-P10-F4B8受限v2历史writer.md)及16项测试，仅空双布局首claim与同handle abort；create-only/文件及目录fsync/原bytes复核，未知留原件阻断，无处置/第二笔准入/终结或Flow。共用目录身份scope与只读完整stat快照分开，原读者不放宽。5文档同步，Runtime/Ops单向边，无owner/依赖图/债务/scanner基线、九源/v1输入/17 Bundle、依赖/迁移或生产变化；仅静态AST/差异审阅，未运行新测试/CI、未推送。

**2026-10-26 F4-B7：CONTRACT_COMPLETE_LOCAL / WRITER_NOT_IMPLEMENTED / C1_OPEN。** F4-B6 PR #2967经CI #7612成功合并564f63d2，Runtime1010/Release45/准确3.12.15回归342通过，含6新增测试，无修复。本批完成[有界追加writer合同](Runtime更新-C1-P10-F4B7有界追加writer合同.md)：首版仅空双布局下一次本机claim及同handle abort，不提供处置/第二笔准入；明确共用scope、create-only/文件与目录fsync、未知阻断与原只读检查保留。5文档同步，无新源码/schema/依赖/迁移、owner/依赖图/债务/scanner基线、R2/root/VM/云/生产变化，未运行新测试/CI、未推送。

**2026-10-26 F4-B6：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / LEGACY_ENTRY_GATE_ONLY / C1_OPEN。** F4-B5 PR #2966经CI #7610成功合并ab49b2c8，Runtime1004/Release45/准确3.12.15回归336通过，含31新增测试，无修复。本批新增[旧入口与双布局门禁](Runtime更新-C1-P10-F4B6旧入口与双布局门禁.md)：固定v2路径存在任何对象均在原全局锁内禁用v1消费/观察，并在持有期复核；v2缺失才保留原v1行为，权限错误不当缺失。6新增测试（history共37项），统一固定布局常量，无v2 writer/finalizer或生产入口切换。3份Python仅静态AST/差异审阅，未运行新测试/CI、未推送；6文档同步，无owner/依赖图/债务/scanner基线、九源/v1输入/17 Bundle、依赖/迁移或root/VM/云/生产变化。

**2026-10-25 F4-B5：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / HISTORY_STRUCTURE_ONLY / C1_OPEN。** F4-B4设计PR #2965经CI #7608（docs-only，1成功/9跳过）合并f7108a58，无修复。本批新增[有界历史只读解释器](Runtime更新-C1-P10-F4B5有界历史只读解释器.md)及31项测试，复用原全局锁与固定v1/v2目录，限256项/单项16KiB/总4MiB，核对事件原bytes、序列/前序、claim/attempt/input及永久消费身份。所有处置声明未认证，UNKNOWN/旧ledger继续阻断，无writer/finalizer/旧入口切换。v1仅抽取私有BASE+lock scope，原消费API不变；Runtime/Ops单向依赖，无owner/依赖图/债务/scanner基线、九源/v1输入/17 Bundle、依赖/数据库迁移变化。3份Python仅静态AST/差异审阅，未运行测试/新CI、未推送；6文档同步，无root/VM/云/生产动作。

**2026-10-25 F4-B4：DESIGN_COMPLETE_LOCAL / HISTORY_IMPLEMENTATION_NOT_STARTED / C1_OPEN。** F4-B3 [PR #2964](https://github.com/sanqin888/sanqinMVP/pull/2964)经[CI #7606](https://github.com/sanqin888/sanqinMVP/actions/runs/40233916932)成功合并9434ab69：Runtime973/Release45/准确3.12.15回归305，含23新增测试；仅修正重排Manifest测试夹具，生产实现未改。本批完成[多事务历史/崩溃协议设计](Runtime更新-C1-P10-F4B4多事务历史与崩溃协议设计.md)：提出固定v2只追加有界历史、永久消费、双布局共同门禁、未知写入/处置声明不放行；下一源码限定真实FD/锁下的只读历史解释器，无writer/finalizer/入口切换。本批7份文档，无新schema/源码/依赖/迁移、R2/root/VM/云/生产动作，无owner/依赖图/债务/scanner基线变化，未运行新测试/CI、未推送。

**2026-10-25 F4-B3：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / READ_ONLY_POSTINSTALL_SCOPE / C1_OPEN。** F4-B2 PR #2963经CI #7603（docs-only，1成功/9跳过）合并2240f5e0，无修复。本批新增[安装后目标独立只读复验](Runtime更新-C1-P10-F4B3安装后目标只读复验.md)及23项测试，保留原双pin request、F3固定路径/F2有限FD树，核对原批准Archive/原Manifest/17成员与原pin三动态文件。仅提取F2共用私有检查，原安装前语义不变；旧观察不升级冻结基线，实际挂载/维护/R2/策略恢复/业务放行/终结权限均false/BLOCKED。Runtime/Ops单向依赖，无owner/依赖图/债务/scanner基线、九源/v1/17 Bundle/依赖/迁移变化。已静态AST/差异审阅，未运行项目测试/新CI，分支feat/c1-p10f4b3-postinstall-review-20261025未推送；无root/VM/云/生产操作。

**2026-10-25 F4-B2：CONTRACT_REVIEW_COMPLETE_LOCAL / FINALIZER_NOT_IMPLEMENTED / C1_OPEN。** F4-B1 [PR #2962](https://github.com/sanqin888/sanqinMVP/pull/2962)经[CI #7601](https://github.com/sanqin888/sanqinMVP/actions/runs/40231097040)成功合并e1b7d9eb：Runtime950/Release45/准确3.12.15回归282，含30新增测试，无修复。本批完成[终结与事故处置合同审阅](Runtime更新-C1-P10-F4B2终结与事故处置合同审阅.md)：现有非空ledger永久阻断，不能靠删除active或追加声明开放下一笔；需真实安装/保留状态/R2终态证据与配套多事务历史/崩溃协议。下一源码优先独立只读安装后目标复验；本批6份文档，无finalizer/schema升级、代码/依赖/迁移、R2或生产操作，无依赖图/债务/scanner基线变化，未运行新测试/CI、未推送。

**2026-10-25 F4-B1：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / LOCAL_CONSUMPTION_ONLY / C1_OPEN。** F4-B设计PR #2961经CI #7599（docs-only，1成功/9跳过）合并dev 99c79221，无修复。新增[本机持久消费内核](Runtime更新-C1-P10-F4B1本机持久消费内核.md)及30项测试：固定既有全安装flock、create-only claim/永久消费副本、文件与父目录fsync、持锁handle、同attempt abort和有界只读事故分类；退出/SIGKILL不清claim，未知阻断。未接Flow/F2/F3/F4-A或R2/云/生产，无效果权限/终结器；仅静态AST与差异审阅，未执行项目测试，分支feat/c1-p10f4b1-durable-admission-20261025未推送。Runtime/Ops同owner单向依赖，无依赖图/债务/scanner基线、九源/v1/17 Bundle、包依赖或数据库迁移变化。下一步先取得实际CI，再审阅独立终结/事故处置与可信组合。

**2026-10-25 F4-B本地设计：DESIGN_COMPLETE_LOCAL / IMPLEMENTATION_NOT_STARTED / C1_OPEN。** F4-A PR #2960经最终CI #7597成功（Runtime920/Release45/准确3.12.15回归252）合并74b6aba6，含20新增测试，无需修复。现已审阅[一次性事务准入/全安装锁](Runtime更新-C1-P10-F4B一次性事务准入与全局锁设计.md)：锁与持久消费分开、未知claim阻断、关闭flock不重放、abort仅本attempt，终结器不靠Flow声明自动放行；与R2真实身份/epoch分工，不再造CAS。下一源码限定本机准入内核与事故分类；本批仅文档，无新锁/ledger/schema/代码、R2或生产变化，未运行新测试/CI、未推送，依赖图/owner/基线不变。


**2026-10-25 F4-A本地实施：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / INERT_PREPARATION_ONLY / C1_OPEN。** F4文档PR #2959经CI #7595（docs-only）合并daaf98cf；按用户授权新增固定root私有父目录、dir_fd/O_EXCL静态目标create-only准备库及20项聚焦测试，保存17+原Manifest/原Archive、文件与全部目录fsync/FD读回及失败残片。只生成被动内容证据，不能resume/消费事务或安装，动态配置不复制；namespace/当前安装/维护/Flow与执行权限false。见[F4-A实现](Runtime更新-C1-P10-F4A-FD安全非活跃准备.md)。本批未调用源码或创建真实目录，R2/九源/v1/17 Bundle不变，无依赖图/owner/基线/迁移变化；仅静态审阅，20项测试未运行，未推送。

已审阅：private_prepare到既有输入/FD锚点/发布/Bundle为Runtime/Ops同owner单向边；无跨上下文债务、循环或scanner基线变化，未执行架构扫描。


**2026-10-25 P10-F4边界审计（本地）：BOUNDARY_AUDIT_COMPLETE_LOCAL / IMPLEMENTATION_NOT_STARTED / C1_OPEN。** F3 PR #2958最终CI #7593成功（Runtime900/Release45/准确3.12.15回归232），已合并64245335。下一步已核对既有prepare的路径写入/目录fsync缺口与R2 CAS职责，形成[事务准入及非活跃准备边界](Runtime更新-C1-P10-F4事务准入与非活跃准备边界.md)：建议先FD安全create-only准备，静态目标材料与冻结后的动态状态分开；ledger后续结合R2身份，不冒充维护CAS或新增第二套epoch。拟议固定目录未创建，未实施新写入或schema；无源码/依赖图/owner/基线/17 Bundle/依赖/迁移/生产变化。本批未运行项目测试/新CI，未推送。


**2026-10-25 P10-F3本地实施：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / FIXED_PATH_REVIEW_ONLY / C1_OPEN。** F2 PR #2957已由最终CI #7591成功（Runtime890/Release45/精确3.12.15回归222）合并63d44cb4，无需修复。本批新增固定/opt/sanq/runtime只读wrapper，复用既有祖先FD规则，持有路径scope内调用F2并退出复核；只新增点时绑定元数据，Host/namespace/维护/事务/Flow/权限仍未认证或false/BLOCKED。10项新测试已编写未运行，见[F3实现](Runtime更新-C1-P10-F3固定Runtime路径只读锚点.md)。无R2实现、原九源/v1/17 Bundle、依赖/数据库/生产变化；静态审阅，未推送。

已审阅本批实现：anchor→readonly_review/source_anchor为Runtime/Ops同owner内单向边；无跨上下文边、owner/债务计数、循环或scanner基线变化。未运行架构扫描。


**2026-10-25 P10-F2本地实施：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / READONLY_REVIEW_ONLY / C1_OPEN。** P10-F1 PR #2956最终head4004fdb6经CI #7589（docs-only）合并9e0f4e87。本批新增外置只读review库及19项聚焦测试，复用目标newest发布校验，借入目录FD核对实际17+Manifest/三保留文件，按当前准确Git SHA源码+发布元数据认证旧摘要身份，不要求旧Archive bytes；保持所有安装/维护/事务权限false。FD不自证固定生产路径、容器/挂载未实测，故不作为正式VERIFY_SOURCE completion。见[F2实现与证据限制](Runtime更新-C1-P10-F2来源与安装只读准入.md)。原九源/输入/17 Bundle及R2实现不变，无依赖或数据库迁移；AST/差异静态审阅，未执行项目测试/真实现场核查，未推送。

本批已审阅：仅Runtime/Ops同owner内新增只读导入；无跨上下文边/owner/债务计数/循环、scanner baseline、兼容或部署单元变化。未执行架构扫描。


**2026-10-25 P10-F1 装配就绪审计（本地）：READINESS_AUDIT_COMPLETE_LOCAL / P10-F_OPEN / C1_OPEN。** 验收归档PR #2955/CI #7587十项成功已合并dev `7c368ca5`。本批核对11阶段+abort真实接线：bootstrap固定9源/只读、loader仅加载三个核心模块；新增adapter须另固集合和导入边界，保持同组StepCompletion类型。prepare默认newest发布策略与固定历史目标存在适用差异，不能静默换目标或放宽校验；核心Lock也不代表持久化准入。已整理[R2交接面及R3/R4开放项与切片](Runtime更新-C1-P10-F完整候选装配就绪审计.md)，R2由另一对话负责。下一块限定来源/当前安装只读准入，尚未编写新代码或接入效果；准确CPython3.12.15及原九源/输入、17 Bundle不变。无依赖图/owner/基线/兼容/数据库变化，无新运行或生产证据；未提交远端。


**2026-10-25 最新验收归档：READ_ONLY_BOOTSTRAP_PASS_SCOPED / ISOLATED_NEGATIVE_PASS_SCOPED / C1_OPEN。** 修复PR #2954经CI #7585成功合并dev `ecf8fc31`；[手动run40210744043](https://github.com/sanqin888/sanqinMVP/actions/runs/40210744043)在该准确head成功完成23项：2基线、2外层未启动拒绝、19 CLI RC2拒绝。原ZIP摘要及69成员/23结果/raw输出已离机核对并归档，`complete=true / flowInvoked=false / productionAuthorized=false`。见[验收记录](evidence/c1-jammy-negative-acceptance-2026-10-25.md)及其原始文本JSON。源码711197d2、三输入及CPython3.12.15对象未变；旧LOCAL/NOT_RUN/失败条目保留历史时点，以本续记为准。P10-E九文件只读切片完成限定验收；P10-F/R2/R3/R4真实效果组合与最终C1裁定仍OPEN，无新增生产操作。本批仅文档归档，未提交远端。

2026-10-25 本批已审阅：仅验收原件文本归档及进度同步；没有源码/导入、跨上下文边、owner、依赖图/债务计数、scanner baseline、兼容路径、17 Bundle、CI、依赖或数据库变化。未运行架构扫描/项目测试。


2026-10-25 C1隔离负例首跑修复：run40209172466在case前祖先检查失败；仅lab的/opt目录本身通过FD准备root:root/0755并增加诊断，保留原检查及23用例。审阅确认无公共边界、owner、依赖图/债务基线或9候选源码/17 Bundle变化；FIX_IMPLEMENTED_LOCAL / LAB_FAILED_BEFORE_CASES。详见[隔离负例审计第7节](Runtime更新-C1同候选隔离负例缺口审计.md)。


**2026-10-25 隔离负例工具实施（本地）：IMPLEMENTED_LOCAL / TESTS_NOT_RUN / LAB_NOT_RUN / C1_OPEN。**审计PR #2951已由CI #7577（docs-only）合并ff95601f。本批新增仅托管Jammy/dev手动可运行的外部lab工具、固定输入fixture、23个真实CLI/外层验收case及5个离线边界测试，复用构建run40192632845的准确Python产物，源码/双输入仍绑定711197d2。一次性runner可写其自己的root/prefix，禁止生产运行；不改9候选源码、17 Bundle、业务或数据库，无owner/依赖图/架构基线变化。AST/YAML/shell/独立输入摘要静态核对通过，未运行项目测试或lab、未推送。

**2026-10-25 同候选负例缺口审计（本地）：**前批PR #2950完整7文件已由最终CI #7575（docs-only）合并3b0d6cf5。已静态核对准确711197d2的8测试文件/203方法，含32个bootstrap方法；fixture模拟进程、根和owner，不替代真实Jammy CLI负例。已复用现有覆盖并限定预启动信任/进程/输入/支持源码/成员/权限/链接对象的最小隔离验收家族，建议下一批实现一次性Jammy负例harness及手动工作流；未编写harness、未执行lab或生产负例。无依赖图/owner/基线、9源码、17 Bundle或数据库变化。详见 [隔离负例审计](Runtime更新-C1同候选隔离负例缺口审计.md)。AUDIT_COMPLETE_LOCAL / LAB_NOT_RUN / C1_OPEN。

**2026-10-25 现场验收续记：PYTHON_INSTALLED_VERIFIED_SCOPED / READ_ONLY_BOOTSTRAP_PASS_SCOPED / C1_OPEN。** CPython3.12.15已在sanq-web准确prefix完成smoke及8368成员字节/权限验收；准确源码711197d2的九文件与三批准输入已root交付，事务c1-assembly-20261025-001得到CANDIDATE_ASSEMBLED / ASSEMBLY_ONLY / flowInvoked=false / 全部权限false / BLOCKED / RC0。GitHub构建run40192632845工具18/产物回归203通过；现场证据为操作者粘贴回执，非签名采集或助手独立执行。无目标Runtime安装、Flow、停服/AWS/数据库效果。详见 [安装与只读验收记录](evidence/c1-prep12-install-bootstrap-acceptance-2026-10-25.md)。下方LOCAL/NOT_RUN属于原实施时点，当前最高状态以本续记为准；仍缺同候选完整负例、R2/R3/R4效果组合及C1最终裁定。

**2026-10-25 PREP-12整体晋级/手动入口对齐（本地）：**用户选择整体dev→main方案，撤回未提交的dev push自动构建入口；保留仅workflow_dispatch与dev双重守卫，运行标题显示分支/完整SHA。PREP-12工具已由PR #2947合并d2fe275d，CI #7566及dev #7567成功；本批尚无CI/远端提交/main晋级/真实构建。仅工作流显示、说明及操作文档变化，无依赖图/架构基线、normal_runtime、17 Bundle或数据库变化；main CI成功的镜像/Bundle自动发布与生产安装/部署分开。详见 [PREP-12](Runtime更新-C1-PREP-12-Python31215可信构建与交付.md)。

**2026-10-25 PREP-12本地实施：**PREP-11已由PR #2946 / CI #7563十项全绿合并 `bdfb25af`。用户现授权 [Python3.12.15可信构建与交付](Runtime更新-C1-PREP-12-Python31215可信构建与交付.md)，新增固定来源/主指纹验签、安全解包、stage清单/关键库归属及归档材料工具、18个离线测试方法和仅dev手动触发的Jammy隔离构建工作流；源码验签/构建/测试均未执行，产物未生成、未推送。**IMPLEMENTED_LOCAL / BUILD_NOT_RUN / C1_OPEN**。现有9文件候选、全部guard、17 Bundle、owner/跨上下文边/scanner baseline、业务和数据库保持原样；构建与测试仅同Runtime/Ops owner关系。

**PR #2946远端验证续记：**19文件已完整提交，源码head `802a0ae8` 的 [CI #7562](https://github.com/sanqin888/sanqinMVP/actions/runs/40166026342) 已通过Runtime848、Release45及精确3.12.15回归203项。E2E因ECR Public镜像拉取Data limit exceeded在测试前阻断，CI服务镜像已最小改回Docker Official上游同标签，最终head仍须全绿再合并；最终Checks/merge以 [PR事件](https://github.com/sanqin888/sanqinMVP/pull/2946) 为准。下一任务为 [PREP-12可信构建与交付](Runtime更新-C1-PREP-12-Python31215可信构建与交付.md)，本批未启动，解释器来源/安装及C1继续OPEN。下方LOCAL/CI_NOT_RUN按实施审阅时点保留。

2026-10-25 **PREP-11 Python3.12.15实施（LOCAL / CI_NOT_RUN / C1_OPEN）**：按用户授权，launch/bootstrap两源码固定3.12.15及版本专属绝对路径；process_check逻辑保持，6个测试文件同步并新增2个输入绑定负例。新增精确版本CI回归，原Runtime/Release步骤保留。见 [实施记录](Runtime更新-C1-PREP-11-Python31215变更审计.md) 与 [九源审阅快照](evidence/c1-prep11-python31215-source-review-2026-10-25.md)。没有导入/owner/依赖边、兼容路径、scanner baseline、17 Bundle或业务模块变化；源码配置和未提交清单不认证实际解释器/平台，未安装或运行正式入口。

2026-10-24 **C1-PREP-11 平台身份/包metadata只读命令（LOCAL / OPERATOR OUTPUT PENDING / C1 OPEN）**：PREP-10已由PR #2944/最终CI #7558 SUCCESS合并 `17188367`；本批 [工作包](Runtime更新-C1-PREP-11实际平台身份与包元数据只读回执.md) 只准备现有普通账号的5条固定读取及RC标记，不运行目标Python，不新增collector/入口/数据消费者或MCP能力。源码九文件、静态/动态依赖边、12-context owner/部署单元、债务/SCC/scanner baseline、兼容、17 Bundle、依赖/锁、CI和数据库均无变化。本地仅文档/命令静态核对；没有运行仓库测试/扫描、现场命令、root交付或实际效果。

2026-10-24 **C1-PREP-10 九文件来源固定与只读验收准备（LOCAL / PLATFORM NOT_RUN / C1 OPEN）**：前批 PR #2943 经最终CI #7553 SUCCESS（Runtime846/Release45）合并 `b7b7f276`；本批 [工作包](Runtime更新-C1-PREP-10候选源码固定与只读验收准备.md) 与 [证据清单](evidence/c1-prep10-source-inventory-2026-10-24.md) 固定同一9文件/78,274源字节及源码审阅包，逐blob与最终已测head相同。仅文档/来源记录；没有任何源码、导入/动态装配边、运行消费方、owner/部署单元、跨上下文债务/SCC/scanner baseline、兼容/旧合同、17 Bundle、依赖/锁/CI或数据库变化。材料清单不被入口消费，不是新的批准/执行协议；未运行项目扫描/测试或真实入口，未交付生产/root材料。后续平台来源/真实输入及effects仍按原候选边界完成。

**C1-PREP-09 交付续记：**[PR #2943](https://github.com/sanqin888/sanqinMVP/pull/2943) 源码 head `97ac6fd3` 的 [CI #7552](https://github.com/sanqin888/sanqinMVP/actions/runs/40149348914) SUCCESS，Runtime 846（含新增32）/ Release 45，无需修复。用户已授权最终 head CI 全绿后合并 dev 并继续；本批先前 LOCAL/NOT_RUN/未推送为历史时点，最终 Checks/merge 以 PR 事件为准；真实来源/执行验收及 C1 仍 OPEN。

2026-10-24 **C1-PREP-09 Python 3.12.3 与只读 Bootstrap（LOCAL / TESTS NOT_RUN / C1 OPEN）**：用户已选择正常 AWS 执行器 Python3.12.3，沿用现有 v1。新增外置 `normal_runtime_bootstrap.py`，只有 stdlib 静态导入；同 Runtime/Ops 内通过固定八模块字节集合接入既有 candidate_scope → process_check/anchor/loader/parser 的装配路径，再取得同一 NormalUpdateFlow 类型，CLI 不调用 run。[工作包](Runtime更新-C1-PREP-09正式Python基线与只读Bootstrap候选.md) 登记固定三文件控制输入、最初 FD 门禁与私有支持模块生命周期、启动前信任限制。没有反向依赖、新跨上下文边/债务、上下文循环、12-context owner/部署单元、兼容登记/旧合同、scanner baseline、17 Bundle、依赖/锁、CI或数据库变化；原支持组件未改。32项真实组件/模拟根和进程测试已编写，仅 AST/导入/差异静态审阅，未扫描或运行项目测试，未创建 PR/部署。

2026-10-24 **C1-PREP-08 进程声明核对（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@fe170ab1` 新增normal_runtime_process_check与18项单元方法，将其接入candidate_scope的pin后/source前；既有scope测试保留21项并增2项进程失败集成方法（共23），保留gc/严格FD集合/借入FD检查。[C1-PREP-08 运行进程声明核对与失败测试](Runtime更新-C1-PREP-08运行进程声明核对与失败测试.md) 记录只读sys/os声明对照、无输出/修复/来源权威及实际平台仍OPEN。新增同owner单向边 process_check→normal_runtime_launch、candidate_scope→process_check，既有loader/anchor/reader方向与同核心不变；无新环、跨上下文边/债务、12-context owner/部署单元/兼容、依赖/锁、CI、17 Bundle或scanner baseline变化，本地未扫描/运行项目测试。前批PR #2940/最终CI #7544已合并，本批独立PR→dev；[PR #2941](https://github.com/sanqin888/sanqinMVP/pull/2941) → dev；完整源码 head `d40c370eb482e52dd61ae6443429834413331859` 的 [CI #7546](https://github.com/sanqin888/sanqinMVP/actions/runs/40146872548) SUCCESS，Runtime `814 tests / OK`（含本批新增20）、Release `45 tests / OK`，Runtime shell语法检查通过，无需CI修复。当前同批只补验证记录，最终 head 仍须实际 CI 全绿才合并；最终 Checks/merge 状态以 PR 事件为准。 C1 OPEN。

2026-10-24 **C1-PREP-07 受保护候选装配（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@c808484c` 新增 `normal_runtime_candidate_scope.py` 与21个虚拟根/真实组件测试方法；新增同owner单向边 candidate_scope→normal_runtime_inputs/normal_runtime_source_anchor/normal_runtime_source_loader，仅组合层掌管顺序/生命周期，低层依赖方向和同一正常核心保留。[C1-PREP-07 受保护候选装配与失败测试](Runtime更新-C1-PREP-07受保护候选装配与失败测试.md) 记录双pin先于I/O、固定root:root真实捕获、源退出复检先于caller、模块scope后关闭及原异常保留；当前仅测试消费，无新增反向引用/环、跨上下文边/债务、12-context owner/部署单元/兼容、依赖/锁、CI、17 Bundle或scanner baseline变化。本地未运行扫描/项目测试，前批PR #2939/最终CI #7538已合并，本批使用独立PR→dev；[PR #2940](https://github.com/sanqin888/sanqinMVP/pull/2940) → dev；修复后源码 head `528088621f06ad7b445fd3cecf56cf3d5a6958c8` 的 [CI #7541](https://github.com/sanqin888/sanqinMVP/actions/runs/40145310353) SUCCESS，Runtime `794 tests / OK`（含本批21）、Release `45 tests / OK`，Runtime shell 语法检查通过。首次 CI #7540 的1项FD基线失败已仅在测试中修复：进入前gc.collect、保留退出时严格集合断言，并增加借入FD身份/存活及根FD关闭检查；未改实现或guard。最终 head `8638f522e04862ba30fb7c4b77ac9bf9b2bae87e` 的 [CI #7544](https://github.com/sanqin888/sanqinMVP/actions/runs/40145422597) SUCCESS（Runtime 794 / Release 45），PR #2940 已 squash 合并 dev `fe170ab1797a7135737d3bd411069ecfeee4fe55`；该批代码已交付，C1 仍 OPEN。 C1 OPEN。

2026-10-24 **C1-PREP-06 固定源码字节加载（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@102eeeb5` 新增 `normal_runtime_source_loader.py` 与30个真实源码/内存及临时FD测试方法；新同owner静态边 loader→normal_runtime_inputs/normal_runtime_launch/normal_runtime_source_snapshot，以及对已固定launch/update/inputs字节的有限装配关系，当前仅测试调用。[C1-PREP-06 固定源码字节加载与失败测试](Runtime更新-C1-PREP-06固定源码字节加载与失败测试.md) 记录全集合先核对/全部预编译、候选独立模块名与类型、无canonical cache/路径回退和registry生命周期；复用现有核心，未增加平行执行器。**无跨上下文导入/债务、新环、12-context owner/部署单元/兼容/17 Bundle、依赖/锁、CI或scanner baseline变化**；本地未运行扫描/项目测试。前批PR #2937/最终CI #7531已合并；完成时已重对齐仅TLS文档/日志变化的 `dev@95d470ca`，保留PR #2938的LAB_ONLY限定结果，无源码或依赖图变化；本批使用独立PR→dev；[PR #2939](https://github.com/sanqin888/sanqinMVP/pull/2939) → dev；完整源码 head `42a5642d9b66f5d55910a9ff0e85847e50c79ad0` 的 [CI #7535](https://github.com/sanqin888/sanqinMVP/actions/runs/40143689266) SUCCESS，Runtime `773 tests / OK`（含本批30）、Release `45 tests / OK`，Runtime shell 语法检查通过，无需 CI 修复。最终 head `ca69f3d293f49d1d7f5b37724facd51ec3d32c7f` 的 [CI #7538](https://github.com/sanqin888/sanqinMVP/actions/runs/40143868669) SUCCESS（Runtime 773 / Release 45），PR #2939 已 squash 合并 dev `c808484c45096e29dd9760892fcf33f0baa497ea`；该批代码已交付，C1 仍 OPEN。不把选定字节加载当先验来源认证、正式bootstrap或任何效果许可，C1 OPEN。

2026-10-24 **C1-PREP-05 固定启动输入（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@3c4823bf` 新增 `normal_runtime_inputs.py` 与28个内存 JSON/摘要负例测试方法，直接复用既有 LaunchMaterials/UpdateRequest；新同 owner 单向边为 `normal_runtime_inputs → normal_runtime_launch / normal_runtime_update`，既有 update→launch 保留，仅测试消费。[C1-PREP-05 固定启动输入解析与失败测试](Runtime更新-C1-PREP-05固定启动输入解析与失败测试.md) 记录解码前双 pin、严格原字节回环、字段/来源与执行边界及剩余缺口。**无跨上下文导入/债务、新环、12-context owner/部署单元/兼容/17 Bundle、依赖/锁或 scanner baseline 变化**；本地未运行扫描器/项目测试，不把解析结果当来源认证/执行许可。前批 PR #2936 / 最终 CI #7527 已合并，本批基线未漂移，使用独立功能分支 PR→dev；[PR #2937](https://github.com/sanqin888/sanqinMVP/pull/2937) → dev；完整源码 head `be783b091bc5604283166d0d92621ddb1840fa53` 的 [CI #7529](https://github.com/sanqin888/sanqinMVP/actions/runs/40141511752) SUCCESS，Runtime `743 tests / OK`（含本批28）、Release `45 tests / OK`，Runtime shell 语法检查通过，无需 CI 修复。最终 head `88a774a2e15daeb7cf171d8f4699bb7cf977a110` 的 [CI #7531](https://github.com/sanqin888/sanqinMVP/actions/runs/40141759436) SUCCESS（Runtime 743 / Release 45），PR #2937 已 squash 合并 dev `102eeeb5ac0c7e6ca658a4436928354925af8559`；该批代码已交付，C1 仍 OPEN。

2026-10-24 **C1-PREP-04 源码目录锚点（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@a667b3a9` 新增 `normal_runtime_source_anchor.py` 及25个虚拟根/真实 FD fixture 测试方法；新同 owner 单向边为 `normal_runtime_source_anchor → normal_runtime_source_snapshot / normal_runtime_launch`，复用 PREP-03，当前仅测试消费。[C1-PREP-04 源码目录锚点与失败测试](Runtime更新-C1-PREP-04源码目录锚点与失败测试.md) 记录当前 namespace `/`→批准 sourceRoot 的逐段 no-follow/祖先边绑定、不可变材料复制、正常/异常 FD 生命周期及剩余信任缺口。**无跨上下文导入/债务、反向引用/依赖环、12-context owner/部署单元/兼容/17 Bundle、依赖/锁或 scanner baseline 变化**；未运行扫描器/项目测试，不能把路径观察升级为来源认证或执行权。前批 PR #2935/最终 CI #7523 已合并；本批基线 dev 未漂移，使用独立功能分支 PR→dev；[PR #2936](https://github.com/sanqin888/sanqinMVP/pull/2936) → dev；完整源码 head `eafe0188a1fe218277d118d7134dd78737b19bf2` 的 [CI #7525](https://github.com/sanqin888/sanqinMVP/actions/runs/40140724214) SUCCESS，Runtime `715 tests / OK`（含本批25）、Release `45 tests / OK`，Runtime shell 语法检查通过，无需 CI 修复。最终 head `78f67dad2b9221f0f383321b0b8eea7b37663345` 的 [CI #7527](https://github.com/sanqin888/sanqinMVP/actions/runs/40140803220) SUCCESS（Runtime 715 / Release 45），PR #2936 已 squash 合并 dev `3c4823bf95672b8930990892cd253aad705754b2`；该批代码已交付，C1 仍 OPEN。

2026-10-24 **C1-PREP-03 受保护源码快照（SOURCE CI VERIFIED / C1 OPEN）**：在 `dev@51c7d01b` 新增 `normal_runtime_source_snapshot.py` 及27个 Linux FD fixture 测试方法。新 Runtime/Ops 内部边为 `normal_runtime_source_snapshot → normal_runtime_launch`，复用 LaunchMaterials/canonical/digest；当前只有测试消费，不接正常更新/生产入口。[C1-PREP-03 受保护源码快照与失败测试](Runtime更新-C1-PREP-03受保护源码快照与失败测试.md) 记录真实目录相对读取、字节固定、身份漂移/异常生命周期及不授信边界。**未新增跨上下文边/直接导入债务、依赖环、12-context owner/部署单元/兼容/17 Bundle/依赖或 scanner baseline 变化**；本地未运行扫描/Runtime 测试；[PR #2935](https://github.com/sanqin888/sanqinMVP/pull/2935) 源码 CI #7522 SUCCESS（Runtime 690 / Release 45），最终 head CI/merge 以 PR 为准。不能把新 reader 视为 bootstrap、外部来源认证或维护能力。前批 PR #2933 / 最终 CI #7518 SUCCESS 已合并，当前本批已提交独立 PR，CI 源码通过，仍不构成 C1 PASS。

2026-10-24 **C1-PREP-02 入口装配与关键来源绑定（SOURCE COMMENT / DOC ONLY / LOCAL）**：在 PR #2930 已合并、PR #2931 后的 `dev@b7e8d882` 仅修改 `normal_runtime_launch.py` 模块注释与 `normal_runtime_update.py` 能力接口注释，按 R0 对齐关键来源及旧摘要/目标原 Archive 的区别。[C1 候选入口装配与关键来源绑定方案](Runtime更新-C1候选入口装配与关键来源绑定方案.md) 已盘点原 11 步+abort 和真实接线缺口，未实现新入口/adapter。**已静态对照，无可执行 AST、导入、函数/字段、12-context owner、直接依赖边/债务、SCC/scanner baseline、兼容、部署单元或 17 Bundle 变化**；本地未运行扫描/Runtime 测试；[PR #2933](https://github.com/sanqin888/sanqinMVP/pull/2933) 源码 head 的 CI #7517 SUCCESS（Runtime 649 / Release 45），当前只补记录，最终 head CI/merge 以 PR 事件为准；代码 guard 与 C1 OPEN 不变。未来实际入口/平台适配应按其真实代码切片同步和验证。

2026-10-24 **C1 最小可信执行基线对齐与候选准备（DOC-ONLY / COMPLETE_LOCAL INVENTORY / C1 OPEN）**：按 R0 D1/§4.1 盘点正常更新核心/启动材料、固定 17 Bundle、R2 Guard/安装清单与离线 CAS/Wire，建立 [C1 最小可信执行基线对齐与候选准备](Runtime更新-C1最小可信执行基线对齐与候选准备.md) 的关键来源/平台/权限缺口和证据复用表；旧全量闭包/第三方见证不再默认强制，SYN 资源隔离保留为条件触发专项，最终 C1 随正式候选验收。本批没有改代码或代码守卫，**12-context owner、跨上下文直接导入/债务、依赖边、SCC/cycle/scanner baseline、兼容登记、部署单元和 17 Bundle 均无变化**；未运行扫描或测试，不把源码盘点登记成生产验证，既有 R2/TLS 就绪审计按原批次保留。

2026-10-23 **R2-A2-3 平台调整与 GitHub Runner 方案退役（REVERT PR / VIRTUALBOX SELECTED）**：[PR #2920](https://github.com/sanqin888/sanqinMVP/pull/2920) 曾新增独立 GitHub VM 探针，但 [Actions #39993752638](https://github.com/sanqin888/sanqinMVP/actions/runs/39993752638) 得到 `KVM_UNAVAILABLE / BLOCKED`；用户选择 VirtualBox 并授权通过新 PR 撤回该 workflow、Runtime 探针、探针 unittest 和专属文档。**保留历史 PR/CI/日志，不重写 Git 历史**。Runtime/Ops owner 下删除的是一个没有生产 consumer 的独立实验入口；未改变 12-context owner、跨上下文直接导入/债务、SCC/cycle/scanner baseline、兼容登记、17 Bundle、正常 CI、依赖/锁文件、Prisma/migration 或部署单元。下一步仅审阅 [R2-A2-3 §9 VirtualBox 就绪门禁](Runtime更新-R2-A2-3隔离启动屏障PoC就绪与持久化前置审计.md)；`VB-01..06 NOT_RUN / P0-01 NOT_RUN / S03 OPEN / C5-G2 NO-GO`。


2026-10-23 **Runtime R2-A2-1 Maintenance Fence 离线模型（SOURCE CI VERIFIED / DEV DELIVERY AUTHORIZED）**：Runtime/Ops 内新增准确原策略/分类、owner/txid/epoch 绑定、双回执持久化意图、连续观察、事故/重载与始终拒绝判定，Clover 开发隧道/管理/系统设施 PRESERVE；仅测试消费。内部边为 `maintenance_fence → maintenance_fence_contract → normal_runtime_launch`，模型也复用 launch 的 canonical/digest；仅 Python 标准库和同 owner 导入。**已静态审阅且 12-context owner、跨上下文直接导入/债务、SCC/cycle/scanner baseline、兼容登记、部署单元和固定 17 Bundle 均无变化**；不接真实持久化/CAS/Host/AWS/正常更新执行能力，不改 CI/依赖锁/Prisma/migration。[PR #2917](https://github.com/sanqin888/sanqinMVP/pull/2917) 源码 `8d2425d9…` 的 [CI #7482](https://github.com/sanqin888/sanqinMVP/actions/runs/39969268220) SUCCESS，Runtime 559（含本批 25）及 Release 45 通过；当前只补文档，最终 head 的 Checks/合并以 PR 事件为准。MCP 未运行测试或依赖扫描；模型全程 BLOCKED，不把合成 FROZEN 记为生产维护成功。详见 [R2-A2 工作包](Runtime更新-R2-A2-MaintenanceFence离线模型与失败测试.md)。

2026-10-22 **Runtime R2-A1 真实生产清单与接口只读核验（LOCAL DOC-ONLY）**：复用既有 MCP 固定系统状态/Compose ps、审阅 GitHub `main` 的生产源码、`dev` Runtime/Release/MCP 与历史备份验收；已确认的 4/4 healthy 不证明实际 restart metadata、Host systemd/cron 或持续维护。新增 R2-A1 审批文档与准确 H01–H10 未执行只读候选，不修改任何源码、生产、17 Bundle、Runtime 正常流程、MCP allowlist、owner、直接跨上下文导入/依赖边/债务、SCC/cycle/scanner baseline、兼容登记、部署单元、CI/依赖锁、Prisma/schema/migration。R2/C4 OPEN、G2 NO-GO，详见 [R2-A1 文档](Runtime更新-R2-A1真实生产清单与接口只读核验.md)。

2026-10-22 **Runtime C1-SYN-001 A0–A2 离线预检（LOCAL SOURCE+TESTS / NOT PUSHED）**：在 Runtime/Ops owner 新增独立的纯内存候选审核函数和聚焦测试，仅由调用方提供三份固定 `.py.txt`/input 字节、预检声明，校验摘要/身份一致性并生成不具执行权的 SYN-01/SYN-02 argv/预算预览；所有授权/生产字段恒 false。文档按已合并 R0 §4.1 继承 C0 `CLOSED / LIMITED-ACCEPTED`，仍要求 SanQ 当次 VM/VDI/SSH 等安全预检和精确 Guest 命令审批，不要求外部见证。**审阅新增源文件仅导入 Python 标准库；测试只导入同一 Runtime/Ops 模块和从 docs 读取冻结惰性字节，不引入新 context owner、跨上下文导入、直接依赖边/债务、SCC/cycle/scanner baseline、临时兼容、17 Bundle、部署单元、CI/锁文件或 Prisma/migration 改动。** 因工具工作区无执行权限，依赖图/测试/CI 未在本地运行；留待授权后 GitHub Actions 检查。无 Guest/SSH/strace/root/AWS/生产操作。详见 [R1-C §18](C5-G2-R1-B-只读GuestFD采集器与执行审批.md) 与 [C1-SYN A0–A2 门禁](R1C-2C-C-C1-SYN-001-A0-A2离线预检与执行审批.md)。

2026-10-20 **Phase E Refund Immediate Canonical Finality Hardening（LOCAL SOURCE / CI PENDING）**：只在 Payments/Clover 既有 adapter/gateway 增加 Refund 精确未决状态的最多两次额外 GET、有界等待与 12 秒启动门禁，现有 POST/恢复不变；Gateway 将明确 PENDING 与明确失败/未知状态的诊断码分开，聚焦 Jest 及 Phase E 文档同步。**无新 owner、直接跨上下文导入/依赖图边/债务、SCC/cycle/scanner baseline、公共 HTTP 字段/路由、Schema/migration、依赖锁、兼容注册、部署拓扑或生产切流变化**；失败分支不降级为成功，Interac 设备交互及 Financial Journal finality 仍另验收。详见 [Phase E](../payments/clover-pos-phase-plan.md)。

2026-10-20 **Runtime R1C-2B 离线动态消费证据审核器（LOCAL SOURCE/TESTS AUTHORED / TESTS NOT RUN / NOT PUSHED）**：承接 R1C-2A PR #2889/CI #7419 success/dev merge `f8dc9808`，在 Runtime/Ops 内独立新增 `r1c2_consumption_offline_review.py` 及聚焦 synthetic unittest。只解析 caller-provided v1 规范 JSON/原始 bytes 与另渠道 supplied pins，拒绝重复键、来源/文件/FD/进程/时序不一致、事件损失/超预算/未知与伪造权限；离线报告永久 `decision=BLOCKED`、权限/独立认证 false。**无新上下文 owner/跨上下文 import、直接导入债务、SCC/cycle/scanner baseline、compat、17 Bundle、部署单元、Prisma/migration、CI/依赖锁变化。** 未执行 tests、Guest/root/AWS/生产。R1/C1 OPEN、G2 NO-GO、S2 daily PAUSED。详见 [R1-C §10](C5-G2-R1-B-只读GuestFD采集器与执行审批.md)。

2026-10-20 **Phase E VOID Immediate Canonical Finality Hardening（LOCAL SOURCE / CI PENDING）**：对真实 Compact 两笔 VOID 的首次 UNKNOWN / 后续既有 Attempt 恢复做无副作用代码审计；在现有 Payments/Clover Gateway 与 Provider Adapter 内限界处理平台传播迟滞（唯一 Terminal ACK 后可有界追加四次 Platform GET，VOIDING 阶段不得终态），加入脱敏诊断和聚焦 Jest。**无新增 owner、跨上下文导入、直接依赖边/债务、SCC/cycle、scanner baseline/allowance、持久化/HTTP/public DTO、compat 注册、部署拓扑、依赖/锁文件或 Prisma migration 变化**；不涉及 Web Ecommerce、Orders/Benefits、POS UI、Runtime/AWS。最终 CI 和首次 POS 真机 E2E 待分别验收。详见 [Phase E](../payments/clover-pos-phase-plan.md)。

2026-10-20 **Runtime R1C-2A 观察覆盖与证据合同冻结（LOCAL DOC-ONLY / REVIEW PENDING）**：承接 R1C-1 PR #2888 / CI #7417 success / `dev@54638f2e`，在 Runtime/Ops owner 内只新增规范性工作包，冻结 COV-01..10 的启动/后代/Python/ELF/文件字节/来源/场景/离机证据边界、有限威胁模型及独立 `sanq.runtime.r1c2-consumption-evidence.v1` 只读候选合同。未实现 2B parser、2C observer 或 R4 effect adapters；所有 v1 回执仍 BLOCKED，S6/C1 OPEN。**无代码导入、上下文 owner/依赖边、直接导入债务、SCC/cycle、scanner baseline、兼容登记、17 Bundle、部署单元或 CI/依赖锁/Prisma/migration 改动。** MCP 无本地 lint/build/test/扫描，未实施真实 Guest/root/生产/AWS 行为。详见 [R1C-2A 合同（§9）](C5-G2-R1-B-只读GuestFD采集器与执行审批.md)。

2026-10-20 **Runtime R1C-1 正常更新流程核心（LOCAL SOURCE/TESTS AUTHORED / NOT RUN / NOT PUSHED）**：新增 Runtime/Ops 内部 NormalUpdateFlow.run，顺序固定为来源准入/私有准备/原状态记录/维护冻结/快照/冻结复核/交接/安装验证/精确策略恢复/恢复验证/最后放行；相关联 typed completion 只作内部声明，不能授信。实例单次 Lock 拒绝并发/重入，异常及中断停止推进并保留未知写入/放行状态，不自动恢复；真实持久准入/屏障/云/安装能力未实现。新增 normal_runtime_launch 从输入 bytes 冻结启动提案，18 个合成测试已编写。内部边 normal_runtime_update → normal_runtime_launch，同 Runtime/Ops owner；新增调用方仅本批测试，**12-context 的所有权、跨上下文导入边/债务、SCC/cycle/scanner baseline、兼容登记及部署单元均不变**，未改旧合同、17 Bundle、CI/依赖锁、Prisma/migration 或现役/生产路径。MCP 未执行扫描/lint/build/test，不冒称 CI/动态消费通过。R1/C1 OPEN、G2 NO-GO、S2 daily PAUSED、C2 有限 CLOSED。详见 [R1C-1 实施包](C5-G2-R1-B-只读GuestFD采集器与执行审批.md#8-r1c-1-正常更新流程核心与执行场景)。

2026-10-20 **Phase E VOID Readiness 最小修复（SOURCE CI VERIFIED / DEVICE PENDING）**：在现有Payments/Clover内收敛VOID/REFUND未知HTTP、VOID发送前facts、Canonical冲突与VOID设备队列/显式空闲Welcome；原Sale preflight不再回写零退款观察。Payments领域从已确认reversal派生实际撤回类别，既有Orchestration additively投影可选 `reversalOutcome`，Web/POS只展示并对响应丢失禁止重复提交。已审阅且**无新增跨上下文导入、owner、依赖边/债务allowance、SCC/cycle、scanner baseline、部署单元或临时兼容路径**；新增字段是兼容扩展，未改旧operation/持久化、Orders/Benefits、生产Web、Prisma/migration、依赖/锁文件、AWS/Runtime。源码 head `06eb1a7d` / [PR #2884](https://github.com/sanqin888/sanqinMVP/pull/2884) / [CI #7407](https://github.com/sanqin888/sanqinMVP/actions/runs/39458387167) SUCCESS，架构 baseline gate及API/Web/Browser检查通过；本次文档最终head仍须CI全绿。MCP未执行本地扫描/测试，源码CI不证明真机通过；仅单进程设备协调，完整Phase E仍OPEN。详见 [Phase E本地准备](../payments/clover-pos-phase-plan.md) 与 [Phase 6后续](phase-6-payments-pos-closeout.md)。

2026-10-20 **Runtime B2-1C 真实 ar/zstd 格式适配（SOURCE IMPLEMENTED / SOURCE CI VERIFIED）**：PR #2883 源码 head `6e8afe04` / CI #7400 success，Runtime 436 tests + paired-image release 45 tests OK（Python 3.14）；本条为合并前证据收口，最终文档 head 仍受 CI 门禁，合并事件以 PR 为准。在原 Runtime/Ops 纯内存 candidate member reviewer 内兼容短 ar 名可选尾斜杠与离机 Python 3.14+ 可选标准库 compression.zstd；明确单标准帧、无字典/拼接、64 MiB 窗口/输出与能力缺失 BLOCKED，不添加外部解码进程、第三方包或安装。A 类同 owner/同 API 和 SCHEMA 的内部能力扩展，B2-1D 既有 SCHEMA 消费无需改变；已审阅且无应用 owner、跨上下文导入、公共合同、依赖图/债务计数、SCC/cycle/scanner baseline、临时兼容路径、CI/锁文件、Bundle17、Prisma 或生产/Guest 配置变化。旧 xz/gzip 及权限 BLOCKED 不变。前置文档 PR #2882 / CI #7398 success 已合并 dev 5223c08f；该 CI 不代表本源码验证。见 [B2-1C §4](C5-G2-R1-B2B2-B21C-deb包内文件与链接候选合同.md)。

2026-10-20 **Runtime R1-B S4/S5（SOURCE MERGED / S5 ORIGINAL-EVIDENCE REVIEW PASS_SCOPED）**：PR #2885 最终 head `0533c209` / CI #7405 success / dev merge `8a99c99eb17a3ff27552e3b0f611204691e72984`；源码 CI #7404 Runtime 465 + release 45 合成测试。操作员经准确一次 root 批准完成 CAPTURE-003，27 项 manifest、三层退出码 0/0/0、三个 FD 共 8,297,330 bytes 和三条链接与既有包成员基线交叉核对通过；原始回执 BLOCKED/false、时钟/独立见证限制保留。此次只续记实测和文档，既有 B1/B3B1/Guest v1、17 Bundle、owner/跨上下文导入/依赖边/债务计数、SCC/scanner baseline、兼容登记、CI/锁/Prisma/生产均不变，MCP 未运行扫描或项目测试。见 [R1-B §6](C5-G2-R1-B-只读GuestFD采集器与执行审批.md)。

2026-10-20 **Runtime R1-C S6 就绪（DOC-ONLY DELIVERY AUTHORIZED / EXECUTOR AND LIVE S6 NOT IMPLEMENTED）**：审阅现有 Runtime 更新声明、准备、lab installer/maintenance、字节绑定和静态线索；缺少可冻结的正式正常更新执行入口和完整动态消费见证。首批范围为同一正常更新核心/入口与场景冻结，再做 bootstrap/import/ELF/dlopen/子进程观察器选型、来源补齐和独立 C1 裁定；不把 lab 演示提升为正式入口。无实现/API/owner/依赖图、债务计数、SCC/cycle/scanner baseline、兼容路径、部署单元或 CI/依赖变化。R1/C1 OPEN、G2 NO-GO、S2 daily PAUSED，C2 有限 CLOSED；未新增 root/Guest/AWS/生产许可。见 [R1-C 工作包](C5-G2-R1-B-只读GuestFD采集器与执行审批.md#7-r1-c-s6-就绪审计与实施拆分)。

2026-10-20 **Phase E Clover Compact Refund Canonical zero-tip + Welcome scoped hotfix（初始源码阶段的历史状态；同日最终验证续记见下方）**：变动限于 Payments/Clover 已有 Platform refund read 映射和 Terminal Refund device interaction；对无小费且 Provider refund 省略 `tipAmount` 的特定情形做审慎映射，对明确非成功/voided 继续 UNKNOWN；设备经既有同进程 device mutation queue 串行操作、确认 IDLE 后 Welcome 仅显示，不影响资金最终性。仅更新 Payments-owned 聚焦回归与阶段进度文档；**未新增跨上下文导入、公共 API/contracts、模块 owner、依赖边、scanner/baseline、SCC/cycle，未改 Web Ecommerce、Prisma、迁移、锁文件、AWS VM/Runtime**。MacBook CAD $5.65 原 Refund 已在 Clover Sandbox Dashboard 可见但 SanQ 仍 `UNKNOWN`，修复未进入 CI、未部署、未实测恢复。见 [Phase E 事故记录](../payments/clover-pos-phase-plan.md)。

2026-10-20 **Phase E Discover Credit Refund 真机与本地持久化有界验收续记（SCOPED SANDBOX VERIFIED / FULL PHASE E OPEN）**：PR #2880 final head `0f9ac930` / CI #7394 `SUCCESS` / squash dev `af2238d46dc37aac8d452baaba08bcd0f68fea40`；MacBook 源码祖先检查 PASS、API 重启，操作员对原 `UNKNOWN` Attempt 执行获授权的唯一一次恢复 POST，HTTP 201 / Canonical `SUCCEEDED`、Order `refunded`，隔离数据库独立读回 `PASS 7/7`（同一个 Refund ID `WD51H52NKNDBM`、原 Sale 退款额 565、SanQ 一个 Refund Attempt）。Clover Test Merchant Dashboard 确认匹配 Refund ID/金额/原付款；首笔 Compact 后续恢复 Welcome，但**在该首笔阶段**新自动 Welcome 尚无另外一次真机主动验收；后续第二笔新交易已完成验收（下条）。**不重复此笔资金操作；仅有界关闭本次 Credit Full Refund；VOID、Interac、异常/权益矩阵与生产切流继续 OPEN。** 本次只同步文档/验证进度，代码 owner、跨上下文导入、依赖边、SCC/cycle、架构 scanner/baseline、HTTP/DB/Prisma/migration、lockfile、生产 Web/AWS VM/Runtime 均无变化；见 [Phase E 验收矩阵](../payments/clover-pos-phase-plan.md)。

2026-10-20 **Phase E PR #2880 自动 Welcome 第二笔独立 Sandbox 真机核验（DEVICE VERIFIED；DOC-ONLY CONTINUATION）**：新 Order `c2c34d11c67982d59b1c0201f`，Clover Payment `HY8KKDPK82HQT`，Refund `76C5ZPZBS0DZT`；日志中退款 Terminal POST 200、设备 status GET 200、**自动 Welcome POST 200**、Platform Refund GET 200、SanQ POST 201，操作者确认 Compact 未人工干预自动回到 Welcome。第二笔尚无独立持久化 7/7，不能超过已有第一笔退款的资金真值证据；取消单打印 `CLIENT_OFFLINE`、kitchen PENDING 与 Payments 验收分离。本次文档进度更正**不新增模块边界、依赖、SCC、架构 baseline 或实现/公共合同/数据库/迁移变化**；Phase E 仅 Credit Refund + 自动 Welcome 双场景 Sandbox 有界关闭，Void/Interac/故障/生产继续 OPEN。见 [Phase E 验收矩阵](../payments/clover-pos-phase-plan.md)。

2026-10-19 **PEM-S1 POS 浏览器黄色未决提示收口（PR #2877 / 最终 head `0e1ba6ed` CI #7387 SUCCESS / dev merge `03b2e350` / MacBook UI OPERATOR VERIFIED / PEM-S1 SANDBOX CLOSED）**：仅修改 Web/POS 的现有 read-only Payment Review + PEM Case GET 消费、浏览器 pending marker/报价缓存的同步；两个数据源沿既有 HTTP/Public contract 获取，未添加 Payments/Clover 基础设施直接导入，不更改 owner、跨上下文导入、路由字段、依赖图/SCC、scanner/baseline、schema/迁移或生产 Ecommerce。新的 `FAILED` 清理只在 `SANDBOX_CONFIRM_UNPAID` Case COMPLETED、同门店/Attempt/金额/External 身份、Benefits RELEASE、Terminal Fence FINALIZED 且无迟到冲突下生效。MacBook 操作员已执行原 Attempt 的独立只读 Prisma 核验并回传 PASS 8/8：同一 PEM Case `COMPLETED`、三次执行含两次历史 `NEEDS_REVIEW`、最终 Payment/Checkout/Benefits/Fence/Recovery 检查点一致，原 Checkout 未生成 SanQ Order；该证据仅覆盖隔离 Sandbox，不把人工判未收款当作 Clover 官方取消。PR 最终 head `0e1ba6ed` 已通过 CI #7387 并合并 `dev`（`03b2e350`）；操作者回传 MacBook POS 截图确认旧黄色未决横幅消失，属于隔离 Sandbox UI 主动验收通过。既有依赖图与 scanner baseline 不变，生产 Web Ecommerce / Production PEM 未验证，不因 Sandbox 收口提升状态。见 [PEM §7](../payments/支付异常管理-PEM.md)。

2026-10-18 **旧隔离维护实验失败路径修复（PR #2874 / SOURCE CI #7379 GREEN / FINAL DOC CHECKS PENDING / NO PRODUCTION CHANGE）**：在 Runtime/Ops 内将 `isolated_maintenance_operator.py` 的恢复移出无条件 finally；失败/可捕获中断不请求自动恢复，仅成功合成实验清理恢复原状态。见 [所属实验与现行修复边界](c5-g2b2b-isolated-operator-rehearsal-2026-10-13.md)。已审阅调用方：执行仅在本模块聚焦测试；其他 probe 仅导入既有常量/文件检查函数。无业务上下文所有权、公共导入方向、依赖边/SCC/scanner baseline 或 Runtime 17 Bundle 变化；无 root/Guest/Docker/AWS/生产、CI/依赖/Prisma 变更；不建立新更新器或关闭 C4/G2。


2026-10-18 **R1 S1 独立 Ubuntu Archive Release 签名采集（LOCAL SOURCE/TESTS ONLY / TESTS NOT RUN / NO REAL GPGV / NOT PUSHED）**：在既有 Runtime/Ops owner 下新增单独外部执行 CLI（固定官方 Archive 域/noble pockets、HTTPS Release+Release.gpg、已有 trusted keyring pin、gpgv、私有证据回执）与 22 项纯离线模拟单元测试。**未**接到 Runtime 17 Bundle、B1/B3B1、应用 owner/依赖边/SCC/scanner、CI、API/HTTP/Prisma、AWS/生产；不添加第三方依赖。不采集 Guest/root。见 [S1 合同](C5-G2-R1-S1-独立Ubuntu签名验真采集程序.md)。S0 身份有限匹配、S1 待真实独立验签、C1 OPEN、G2 NO-GO、S2 PAUSED。


2026-10-18 **R1 B2-1 实际 Ubuntu 官方来源与隔离 Guest/root 取证审批（LOCAL DOCUMENT-ONLY；S0/S1 已授权但实时证据 BLOCKED / NO GUEST-ROOT EXECUTION）**：基于 B2-1D PR #2871 / CI #7373 全绿、dev `e5f2e643`，冻结准确 C2 Source/Snapshot/Recovered VM/VDI 身份、Ubuntu key/signature/Release→Packages→deb/member 信任链、Host5/Guest9 非 root 原始命令与未来 root collector 逐阶段授权门禁。见 [审批包](C5-G2-R1-B21-真实Ubuntu来源与GuestRoot取证审批包.md)。无业务 owner/import、依赖边/SCC/scanner baseline、Bundle17、API/Prisma、CI/依赖/AWS/生产变化；**无下载/GPG/Host/Guest/root/VM 执行**。C2 有界 CLOSED，C1 OPEN、G2 NO-GO、S2 PAUSED。


2026-10-18 **R1 B2B2-B2 B2-1D（LOCAL SOURCE + SYNTHETIC TESTS AUTHORED / NOT RUN）**：外置 Runtime/Ops 新增 B3A manifest ↔ 多个 B2-1C 候选 package receipts 的纯内存唯一路由与漏项核验，无下载、root/VM、GPG/独立来源认证或生产授权；见 [B2-1D 合同](C5-G2-R1-B2B2-B21D-跨包文件归属候选审阅.md)。无业务上下文 owner/import、直接依赖边、SCC/cycle/scanner baseline、HTTP/Prisma、冻结 17 Bundle、CI/依赖锁文件、AWS/生产改变。B2-1C PR #2870 / CI #7371 已合并 dev `3c623b88`；C2 有界 CLOSED、C1 OPEN、G2 NO-GO / S2 PAUSED。


2026-10-18 **R1 B2B2-B2 B2-1C（LOCAL SOURCE / SYNTHETIC TESTS AUTHORED / NOT RUN）**：在 Runtime/Ops 现有边界新增单个 .deb ar/data.tar.xz 或 gzip 的 candidate file-member SHA/link text 离线核对及合成负例，始终 BLOCKED；不对官方 GPG 来源或真实 Guest/root 提升权威。参见 [B2-1C 包内成员合同](C5-G2-R1-B2B2-B21C-deb包内文件与链接候选合同.md)。无业务 owner/跨上下文导入、依赖边/SCC/cycle/scanner baseline、HTTP/Prisma、冻结 Runtime 17 Bundle、CI/依赖锁、AWS/生产变化。B2-1B PR #2869 / CI #7369 合并 dev e823bb16；C2 CLOSED（有界）、C1 OPEN、C5-G2 NO-GO / S2 PAUSED。


2026-10-18 **R1 B2B2-B2 B2-1B Ubuntu 来源原始字节链（LOCAL SOURCE / TESTS AUTHORED / NOT RUN）**：外置 Runtime/Ops 新增纯内存 Release → Packages[.xz] → .deb 候选 SHA/大小/路径与版本交叉审核及合成负例，始终 BLOCKED；不进行真实 Ubuntu GPG/官方签名鉴证、deb 内文件/链接认证或 Guest/root FD 操作。详见 [B2-1B 来源合同](C5-G2-R1-B2B2-B21B-Ubuntu原始字节链合同.md)。无业务 owner/import、直接依赖边、SCC/cycle/scanner baseline/allowance、HTTP/DB/Prisma、17 Runtime Bundle、CI/锁文件/AWS/生产变更；B2-1A PR #2868 / CI #7367 已合并 dev `5711aa12`。C2 有界 CLOSED，C1 OPEN、C5-G2 NO-GO、S2 PAUSED。

2026-10-18 **R1 B2B2-B2 B2-1A（LOCAL SOURCE + SYNTHETIC TESTS AUTHORED / NOT RUN）**：在外置 Runtime/Ops 新增固定 C2 虚拟机与快照身份的 Host/Guest 只读原始 byte/argv/rc/摘要交叉审核合同，不运行任何真实平台/Guest 命令；参见 [B2-1A 审批包](C5-G2-R1-B2B2-B21A-原始只读取证审批包.md)。仅普通数据与测试、始终 BLOCKED；无应用业务模块 import/owner、SCC/cycle/scanner baseline/allowance、HTTP/数据/Prisma/迁移、17 Runtime Bundle、CI/依赖/生产或 AWS 修改。B2-0 PR #2867/CI #7365 已成功合并 dev `b95f09e1`，但不认证 C1；C2 有界 CLOSED/C1 OPEN/C5-G2 NO-GO/S2 PAUSED。

2026-10-18 **R1 B4B-3B-2B2-B2 第一批 B2-0（LOCAL SOURCE / TESTS AUTHORED / NOT RUN / NOT PUSHED）**：在外置 Runtime/Ops 新增纯内存 Guest packet 合同、独立离机材料一致性审阅与合成负例；B2-1 只读取证方案单独冻结（[设计与合同](C5-G2-R1-B2B2-B2-取证合同与离机审核.md)）。未打开真实 Host/Guest/root/发行包、未提升来源或生产权限，全部结果仍 BLOCKED。**没有**业务上下文 owner/直接导入方向变更、SCC/cycle/scanner/allowlist 基线变化、HTTP/PWA/数据/Prisma、Runtime 17 项、CI/依赖、容器/AWS/生产执行变化；此前 C2 CLOSED（有界）、C1/C3–C7 OPEN、C8 NOT REQUESTED、G2 NO-GO、S2 PAUSED 维持。

2026-10-18 **C2 N-07 最终证据裁定 / 限定关闭（当前结论）**：在最新 dev 的 [B2B2 §9.6](C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md) 内，依据已验 C2-0/C2-1 原始归档、Snapshot→独立 VM/base VDI、22 项 Guest 和 Host-only HTTP，正式接受 N-07 历史 Host 独立签认/部分 SSH 外层 rc/新 Host 查询未独立离机封存等**限定残余风险**，仅将「可丢弃隔离 VirtualBox 合成新实例恢复」**C2 CLOSED / LIMITED-ACCEPTED**。不提高证据来源权威，不声称生产真实性、快照时点全盘证明或根权限认证；C1/C3–C7 OPEN、C8 NOT REQUESTED、C5-G2 NO-GO、S2 PAUSED。PR #2864 AWS 整机快照 RUNTIME-SNAPSHOT-01 / MAINT-RESTART-01、R2/R3/R4/S01–S12 与真实同平台 DR 仍未实施/未通过。本文旧日期下的 `C2 OPEN` 是彼时状态，不反向改写历史。**仅文档状态与证据风险裁定，代码 owner/依赖边/SCC/scanner/Runtime 17、CI/依赖/Prisma、VM/生产均不变**。

## 2026-10-18 Runtime AWS 快照与维护冻结文档对齐

用户批准 RUNTIME-SNAPSHOT-01 / MAINT-RESTART-01；现行合同见 [AWS 快照与维护冻结方案](Runtime更新-AWS快照与维护冻结方案.md) 与修订 R0。代码创建更新前准确手动快照；快照前容器 no/正常停服/禁入，失败维持维护并走独立新实例恢复；旧 Kit/故障机自举退出必做。仅改变文档操作合同与验收映射，没有源码 owner/依赖边/SCC/架构扫描基线变化，没有 17 Bundle、CI、依赖、schema/Prisma 或现役 Runtime 变化。功能未实现、AWS 未验收、C5-G2 NO-GO；下文旧日期条目保留当时范围。

2026-10-18 **C2-CHANGE-01 直接变更 C2 验收合同（LOCAL DOCUMENT-ONLY，用户已明确批准方案 B）**：将旧 VirtualBox 原机 `snapshot restore` 强制要求**删除并替换**为「指定 Snapshot → 独立新实例」N-01–N-07 唯一正式标准；保留现有 C2-0/C2-1A–D 有限证据与历史原始事实，未自动升级 PASS。此改动仅 Runtime/Ops 恢复门禁**文档语义**，**无**应用上下文 owner、直接导入/依赖边、SCC/cycle/scanner baseline、HTTP/数据持久化、Runtime 17 文件 Bundle、CI/依赖/Prisma 或 VM/生产运行变更。D1–D5 及 C1/C3–C8 保持，C1/C2 OPEN、C5-G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。详见 [R0](Runtime更新-R0冻结设计.md) 和 [B2B2 当前 §7.3](C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md)。

2026-10-18 **C2-0 / C2-1A–D Host/Guest 与生产式新实例恢复模拟（操作员实测、仓库仅文档同步）**：VirtualBox Test-02 Host-only 普通用户观察、从批准 snapshot 克隆独立新 VM、合成 HTTP endpoint 接管/受控停止、Mac/Google Drive 下载 SHA256 对照均有用户报告证据；**现行 C2-CHANGE-01 已将旧原机 `snapshot restore` 强制条件替换为新实例恢复 N-01–N-07**；2026-10-18 C2-CHANGE-02 已将 Marker A/B 从强制门禁调整为**独立审阅既有原件的 A/B 证据充分性**；C2-0/C2-1 归档 SHA 通过、22 项 Guest 中 19 同值、3 项预期动态差异。来源 Host 独立真实性和若干 SSH rc 仍存在限制；无 Marker 不再等于自动重测或失败，不能据此认证完整生产 DR、C1 root-anchor 或 C2 全门禁 PASS。此文档批**没有改变代码、业务所有权、跨上下文依赖边、SCC/scanner baseline、Runtime 17 项 Bundle、CI/依赖/Prisma、HTTP/数据合同或 VM/生产配置**；只更新 R0/G2 / [B2B2 §9](C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md) 与 [Lightsail DR 草案（备份恢复手册附录 A）](../runbooks/backup-recovery.zh-CN.md) 口径。C1/C2 OPEN / C5-G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。

2026-10-18 **R1 B4B-3B-2B2-B1 受限 symlink FD 候选解析（已合并 PR #2861 / CI #7352 选中作业 success / dev `5d69eb81`；仅合成/非授权）**：按 #2860 已合并的 B2B2-B/C2 设计，新增外置 `ops/runtime/root_python_dependency_alias_fds.py` 与私有 Linux 树合成测试；以调用方提供且不自证的 root FD、B3A manifest/pin、精确 symlink 声明为输入，使用 O_PATH+O_NOFOLLOW 持有链接实体、按受控相对/绝对路径在锚点内展开、`mnt_id`/mount namespace/metadata fail-closed 复核；提供仅借出的只读 file FD 和 BLOCKED 非授权轨迹。**不修改 B2B1 严格 nofollow、B3A/observer/offline、业务 owner/依赖边/SCC/scanner baseline、公共合同/DB/Prisma、Runtime 17 成员、CI/锁文件/权限或生产状态**。未 Guest/root、C2 restore、离机来源或动态依赖认证。详见 [B2B2-B1 进度](C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md#8-2026-10-18--b4b-3b-2b2-b1-合成受限-fd-开链本地实施待审阅)。C1/C2 OPEN、C5-G2 NO-GO / S2 PAUSED。

2026-10-18 **R1 B4B-3B-2B2-B 受控解析专项评审/C2 就绪（LOCAL DOCUMENT-ONLY / NOT IMPLEMENTED / NOT TESTED）**：只在外置 Runtime/Ops 合同准备根锚、symlink/loader、FD/独立 pin、重复 inode、mount/namespace/竞态、预算、C2 Guest 取证/快照恢复及负例矩阵；源码解析器尚未开发，C2 restore/root 未执行。**没有业务 owner、跨上下文导入、依赖边、SCC/cycle/scanner baseline、17 文件 Bundle、公共 HTTP/持久化合同、CI/依赖/Prisma、运行态变更。** B2B1 `O_NOFOLLOW` 不变，B2B2-A #2859 已合并且仅合成 CI GREEN；参见 [B2B2-B/C2 专项评审](C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md)。**C1/C2 OPEN，C5-G2 NO-GO / S2 PAUSED**。

2026-10-18 **R1 B4B-3B-2B2-A 纯内存 usrmerge 前缀声明模型（MERGED / SYNTHETIC CI GREEN：PR #2859，final head `d366d62a906fe5060f1dbfe85b6e930bfbe77dab`，CI #7348/run `39101080529`，dev merge `d5a8ba0dfc45ed349aa65edba160b0ffa5ee4386`）**：基于 PR #2858 / CI #7346 合并后的 dev `c9db47b7`，新增外置 `ops/runtime/root_python_usrmerge_alias_claims.py` 与合成负向测试，仅复核 B4B-3A 输入图与 `/lib`、`/lib64` 两类提议映射的有限结构；不读取/解析真实文件、symlink、FD、root/Guest 或外部可信 pin。**无业务 owner、跨上下文导入债务、SCC/cycle/scanner baseline、正式 Runtime 17 文件 Bundle、HTTP/持久化公共合同、CI/锁文件/Prisma/生产状态变化。** B2B1 严格 no-follow 不变；B2B2-B 真实证据链另审，C1/C2 未关闭。详见 `docs/architecture/C5-G2-B4B3B2B2-Ubuntu别名与可信锚点评审.md`；C5-G2 NO-GO / S2 PAUSED。

2026-10-18 **R1 B4B-3B-2B1 候选路径安全 FD 打开（PR #2857 / CI #7344 / dev `1a82caff`；合成验证）**：新增外置 `ops/runtime/root_python_dependency_path_fds.py` 与非 root 合成临时树测试，借助独立预开 root-anchor FD 与既有 B4B-3A manifest 对路径每段采用 `O_NOFOLLOW`、入口身份/权限和完成后复核；真实根锚、usrmerge 符号链接、外部 pin 和完整执行闭包均尚未认证。不增加安装能力。**无业务 owner、上下文跨界 import、SCC/架构 scanner baseline/allowance、公共 HTTP contract、Runtime 冻结 17 成员、CI/依赖/Schema/Prisma/生产部署变化**。R0 D1–D5、C1/C2 仍开放。详见 `docs/architecture/C5-G2-B4B3B2B1-受控路径FD候选开启.md`。G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。

2026-10-17 **R1 B4B-3B-2A 静态依赖线索（本地待审 / 未运行）**：新增外置 Runtime `ops/runtime/root_python_elf_static_hints.py` 与非 root 人工字节测试，仅内存解析 Python AST import 和 ELF64 x86-64 DT_NEEDED，永不提供生产授权，不打开真实文件、执行 Python/native 模块或验证外部来源。**无任何业务上下文 owner、跨上下文 import/依赖边、SCC/scanner、公共合同、冻结 Runtime 17 成员、CI、Prisma/schema/migration、依赖锁或生产部署变化。** R0 D1–D5 不变，真正 Guest FD→路径与动态闭包仍未证明。详情：`docs/architecture/C5-G2-B4B3B2A-Python与ELF静态依赖线索.md`。G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。

2026-10-17 **R1 B4B-3B-1 只读 FD 候选证据 + 离机摘要比对（MCP-workspace LOCAL，未运行）**：新增 Runtime 外置非授权 `root_python_dependency_fd_observer.py`、`root_python_dependency_offline_review.py` 与非 root 合成测试；延续 R0 D1 单平台有限可信路线，仅对预打开 FD 字节/metadata、分别提出的 pin 做候选一致性检查，明确 FD→路径/系统发行来源/动态 Python/ELF 依赖尚未独立认证。**没有业务上下文 ownership、公共 contract、直接 import debt、跨上下文依赖边、SCC/scanner baseline、Bundle 17 成员、CI、Prisma、锁文件、部署/运行态变化；C1/C2 不因此关闭。** 详见 `docs/architecture/C5-G2-B4B3B1-只读FD证据与离机比对.md`。C5-G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。

> **R0 现行口径（2026-10-17 Toronto）：**用户已批准 D1–D5 推荐方案；[Runtime 更新 R0 冻结设计](Runtime更新-R0冻结设计.md) 统一当前决策、门禁与执行顺序。**R0 DESIGN FROZEN / C5-G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED**。设计批准不等于真实安装、恢复验收或生产命令授权；S2 暂缓不表示现役备份 timer 已停。

本次仅文档：Runtime 决策/队列统一，无 owner、依赖边、公共合同、SCC/cycle、scanner/baseline、Bundle 17 成员或数据库变更；既有 PEM 迁移要求保留。

2026-10-17 **PEM Payments Exception Management（本地源码待审 / MIGRATION REQUIRED）**：Payments 内新增案例/审计/审批/执行 Owner 与 Prisma adapter、公开狭窄的 case/terminal guard 能力；Orchestration 使用 Payments 公共 API 编排现有 Checkout/Benefits/Terminal，POS/Admin 只是访问通道。未新增跨上下文深层导入或 owner 偷写、未新增循环/SCC/scanner allowance 或部署单元；直接边/基线须待最终 GitHub scanner 确认。**新增四张 additive-only Prisma 表与 POS/Admin 新增 HTTP 合同**，但无现有 schema 删除、未改现有支付外部供应商/Web Ecommerce、无新依赖或 CI 工作流变更；本地未执行 lint/build/test，schema migration 尚需用户本地生成。授权修改的 Sandbox ALL_ATTEMPTS_FAILED 案件不等于 Clover 原始 209 证据，生产仍禁止未决资金的人工强制结案。详细：docs/payments/支付异常管理-PEM.md。

2026-10-17 **C5-G2 B02-B4B-3A 独立 Python 依赖清单第一批（已合并，合成 CI 通过）**：新增 ops/runtime/root_python_dependency_manifest.py 以及仅内存合成测试，支持声明式 Python 3.12 标准库模块与 package、原生扩展、ELF loader、native library、builtin/frozen/vDSO 的 SHA-256/依赖图结构一致性检查。独立新组件永久 BLOCKED、不读取真实主机、不执行、不介入 B4B-1/B4B-2。**无任何业务上下文跨模块导入、公共合同、所有者、SCC/cycle、架构 scanner/baseline、Frozen Runtime 17 成员、CI、Prisma/schema/migration、依赖清单或生产操作变化**。PR #2848 / merge `dda7698e00effc37e1e8a76aba7c43e50f8f4061` / CI #7315 已通过；仅合成清单校验，未进行真实 Guest/root 采集或执行。详情：docs/architecture/C5-G2-B4B3A-Python依赖闭包清单.md。C5-G2 NO-GO / S2 DAILY CONFIG EXPANSION PAUSED。

2026-10-17 **S5-M04-D — Payments Clover multi-card collection + POS Web unresolved review UX** LOCAL / USER REVIEW PENDING on fix/clover-s5-m04-multi-attempt-canonical-and-pos-review-dismiss-20261017. Payments Clover infrastructure owns bounded Platform v3 pages and strict multi-Payment canonical evidence; existing TerminalPaymentService alone gates original Sale 209 cancellation, then existing Checkout/Benefits/Terminal Fence owners process terminal facts. POS Web adds per-Attempt dismissal, the existing read-only Review GET and the authorized S5-M10 Store-wide passive review projection (additive optional `activeItems`: ten latest unresolved POS checkouts, versus unchanged `items`: 25 historic release/long-wait rows). This adds no new external route or financial authority; Orchestration continues reading only its owned Checkout table with existing Store scoping. **No new context import, owner crossing, SCC/allowance/baseline, schema/migration, dependency, new HTTP route, CI or production Web Ecommerce change.** Historical RECONCILING missing original 209 evidence remains fail-closed. Owner docs/payments/clover-pos-phase-plan.md S5-M04-D.

2026-10-17 **C-2C7 S5-B3-C Compact LAN Sandbox manual entry + read-only POS status fallback** is **LOCAL SOURCE / REGRESSIONS AUTHORED / NOT RUN / USER REVIEW PENDING** on `feat/clover-s5b3-lan-manual-entry-pos-payment-status-fallback-20261017` from `origin/dev@22f42211`. Payments-owned Clover provider config accepts opt-in exact Sandbox or private IPv4 HTTPS:12346 Terminal URLs only behind loopback DB/development/Test Merchant gates; POS Web client adds an original-Attempt Review GET fallback for lost WebSocket. Existing Orchestration fetches the already-completed Orders-owned stable Order through its pre-existing `POS_ORDER_OPERATIONS` public port; Review GET response fields are backward-compatible enriched only for COMPLETED checkouts. **No new cross-context import/dependency edge, context owner shift, SCC/cycle, scanner allowance, architecture baseline, schema/migration, dependency manifest, CI workflow, provider finality, or production Web Ecommerce change.** This does not prove Compact manual-keypad capability nor resolve unverified physical device/merchant binding. Owner source: `docs/payments/clover-pos-phase-plan.md` §S5-B3-C; phase: `docs/architecture/phase-6-payments-pos-closeout.md`; worklog: `docs/architecture/modularization-worklog2.md`.

2026-10-17 **C5-G2 B02-B4B-2 later operator-reported Guest root synthetic experiment**: 8/8 *narrow* cases observed as expected (1 fixed-byte root happy path, 6 fail-closed abnormal fixtures, 1 deterministic capture-then-path-replace). Snapshot restore intentionally untested; independent root witness, complete dependency trust, whole-host isolation/admission and production safety remain OPEN. **No new source dependency graph/SCC, module owner, external contract, scanner baseline, Runtime Bundle membership, Prisma/schema, CI, production runtime or backup behavior changed by this documentation-only closeout.** See `docs/architecture/c5-g2b4b2-disposable-guest-byte-consumption-acceptance-2026-10-17.md` §6. **G2 NO-GO / S2 PAUSED.** The following entry preserves the earlier source-authoring state.

2026-10-17 **C5-G2 B02-B4B-2 synthetic disposable guest byte-consumption harness**: local-only source and nonroot tests, UNRUN / user review pending. New external `ops/runtime/g2b4b2_disposable_guest_byte_consumer.py` compiles only exact synthetic fixed bytes from a private `/tmp/sanq-g2b4b2-lab-*` fixture. No existing production root entrypoint, business context owner, context graph/SCC, public contract, schema/Prisma, CI workflow, or frozen 17-member Runtime Bundle change. No remote guest connection; no root run. See `docs/architecture/c5-g2b4b2-disposable-guest-byte-consumption-acceptance-2026-10-17.md`.


2026-10-16 **C5-G2 B02-B4B-1 non-executing trusted Bootstrap blueprint**: local source and synthetic tests authored; tests not run / user review pending. External `ops/runtime/trusted_root_bootstrap_blueprint.py` composes B4A source snapshot identity with caller-claimed Bootstrap/interpreter/direct-import metadata. No root execution or public surface. **No business context owner/import change, SCC or dependency-graph/architecture baseline delta, Prisma/schema/migration, external HTTP, CI workflow, or fixed 17-member Runtime Bundle change**; production C5-G2 NO-GO and S2 PAUSED.


2026-10-16 **C5-G2 B02-B4A inert execution-material binding model**: LOCAL SOURCE + SYNTHETIC UNIT TESTS AUTHORED / NOT RUN / REVIEW PENDING. External `ops/runtime/root_operator_execution_binding.py` is pure negative-only modeling with no execution, OS operations or consumer cutover; it is excluded from the exact 17-file Runtime Bundle. **No context owner, public API, direct-import debt, dependency graph, SCC/cycle, architecture scanner baseline, Prisma/schema, CI workflow or production change**. All installation authority stays false. See `docs/architecture/c5-g2-trusted-runtime-contract-2026-10-13.md`.


2026-10-16 **C5-G2 B02-B3 root-private source delivery kernel** is **local-only/untested/review pending**. Added offline fixed-FD create-only source delivery and synthetic tests outside the fixed 17-file Runtime Bundle. There is **no change to context ownership, public APIs, import dependencies/SCCs, architecture scanner baseline, schema/migration, CI workflow, production services or backup owner**. All delivery receipts remain non-authorizing; G2 NO-GO.


2026-10-16 **C5-G2 B02-B2 read-only root-private FD source verifier**: local source and isolated synthetic tests written, NOT RUN/NO PR. New external `ops/runtime/root_private_source_fd.py` introduces no business-context ownership or import edge, no cycle/scanner baseline adjustment, public HTTP/API, schema, dependency or Runtime 17-source-member change. All inspection receipts disallow installation and explicitly do not authenticate anchor provenance or independent witness; C5-G2 remains NO-GO.


2026-10-16 **C5-G2 B02-B one-shot root operator admission source skeleton**: local-source / tests authored, NOT RUN, not committed or pushed. New `ops/runtime/trusted_root_operator_gate.py` is an inert structural admission contract, not an executable/root actor; all proposed production operations permanently return BLOCKED. **No dependency graph, SCC, scanner baseline, business-context import/owner, public HTTP, Prisma/schema/migration or 17-member Runtime Bundle change**; production G2 remains NO-GO.


2026-10-16 **C5-G2 B02-A inert root-operator source-evidence structural reviewer** is **LOCAL SOURCE / UNIT TESTS AUTHORED / NOT RUN / NO GRAPH OR BASELINE CHANGE** on `feat/c5-g2-b02a-trusted-source-preflight-20261016`. New `ops/runtime/trusted_operator_source_review.py` is deliberately outside the fixed Runtime Bundle and has no privileged filesystem access, installer execution, business-context ownership, public API, Prisma/schema, dependency, import-edge/SCC/scanner allowance or `tools/architecture/context-baseline.json` impact. It can reject inconsistent evidence but never grant source authentication, quiescence, kit acceptance or production install. See `docs/architecture/c5-g2-trusted-runtime-contract-2026-10-13.md`; G2 NO-GO and S2 paused remain.


2026-10-16 **C5 Batch A06 Prisma migrate-status strict classification** is **LOCAL SOURCE / FOCUSED REGRESSION TESTS AUTHORED / NOT RUN / USER REVIEW PENDING / NO GRAPH OR BASELINE CHANGE** on `feat/c5-batch-a-a06-prisma-status-guard-20261016` after A08 PR #2834 merge. Runtime/Release Ops owner tightens only its existing Python CLI output interpretation against pinned Prisma 6.19.1; no changes to business context ownership, runtime imports, public API/Prisma schema, dependency scanner, SCC/cycle, `tools/architecture/context-baseline.json` or cross-module allowances. Unknown migration status blocks deployment before PENDING or other mutation; previous manual migration approval remains. See `docs/architecture/postmod-ghcr-deploy-simplification-2026-10-08.md` §A06 and `docs/architecture/modularization-worklog-runtime-c5.md`. Production C5-G2 remains NO-GO / S2 paused.

2026-10-16 **C-2C7 S5-B1 Checkout RELEASE-gated Terminal Fence/customer Retry safety fix** is **LOCAL SOURCE + TESTS AUTHORED / NOT RUN / USER REVIEW PENDING / NO ARCHITECTURE GRAPH OR BASELINE CHANGE** on `fix/clover-c2c7-s5b1-release-gated-terminal-retry` from `origin/dev@2d539b7c` (S4 closeout PR #2831, post-merge CI #7276 seven green). Inside the existing POS payment orchestration owner, customer-prompt completion now re-reads `PaymentCheckoutAttempt` via its established service, requires matching original Payment/Attempt definitive `DECLINED/FAILED` and durable `benefitsReleasedAt`, then delegates terminal-finishing to the existing Payments capability; customer Retry is published only after that capability confirms ready. No Checkout/Benefits owner command is relocated, no Payments import of checkout internals is introduced, and the Benefits release worker retains its existing recovery responsibility. Production Web Clover Ecommerce remains unchanged; POS realtime event field names and shape stay the same (only event timing/decision changes to fail-closed). No new runtime/public import edge, SCC/cycle, scanner exception, direct-import count, `tools/architecture/context-baseline.json`, Prisma migration/schema, dependency or runtime topology change. S5-B2's real nonzero points/balance/coupon+card flow is an **operator-only future acceptance** after the reviewed patch lands in dev; no MacBook DB/Compact operation performed by the assistant. Owner plan: `docs/payments/clover-pos-phase-plan.md` §S5-B1/S5-B2; architecture context: `docs/architecture/phase-6-payments-pos-closeout.md`; worklog: `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 S4 scoped Final Closeout + S5 Benefits/Cancellation readiness (documentation-only)** is **LOCAL DOCUMENTATION REVIEW PENDING / NOT PUSHED / NO NEW GRAPH EDGE** on `docs/clover-c2c7-s4-scoped-closeout-s5-readiness` from `origin/dev@8b59b218`; latest dev CI #7274 seven green. Historical S4-B/C/D mock CI and P1-A/B PR CI all green. Operator MacBook evidence now proves P1-A *real PostgreSQL* 2-process CAS (winner=1, loser=1, repeat=0, scratch cleanup) and P1-B *disposable Node SIGKILL* followed by a new real-DB process (claim consumed, no resumed Sale, synthetic `SALE_IN_FLIGHT` fence persisted, exact cleanup); neither proves a full Nest API/Benefits/Order restart or real device faults. S4-A Merchant UI/browser/API observations remain limited to displayed transactions/available log scope. **S4 SOFTWARE + CONTROLLED SANDBOX PAYMENT SAFETY = VERIFIED / SCOPED CLOSED**, whereas physical Compact fault scenarios, separate direct Clover clients, cross-executor terminal lease, evidence-first unresolved-claim operations and nonzero Benefits lifecycle remain explicitly conditional/deferred with hard future gates; `C-2C7 FULL / PRODUCTION CUTOVER` is not closed. `S5-A` is planned as read-only owner-contract/fixture inventory, followed only after review by `S5-B` tests and separately authorized S5-C real isolated Benefits/cancellation exercise. Payments stays sole owner of canonical funds/Terminal fencing; Orchestration coordinates Checkout and Benefits owner ports; no business-context import, SCC/cycle, contract/public API, new persistence edge, schema/migration, dependency, CI workflow, feature flag, production Web Ecommerce, architecture scanner allowance or `tools/architecture/context-baseline.json` change. Authoritative evidence/risk IDs S4-R01..R07 and matrix S5-M01..M10: `docs/payments/clover-pos-phase-plan.md`; dated record: `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 P1-B actual process-kill/PostgreSQL persisted original-504 claim harness** is **LOCAL HARNESS AUTHORED / NOT RUN / REVIEW PENDING / NO GRAPH OR BASELINE CHANGE** on `test/clover-c2c7-p1b-process-kill-postgres-recovery` from `origin/dev@172ae080`. New `apps/api/test/manual/clover-s4-p1b-restart.cjs` is an explicit MacBook-only opt-in test script: a child process makes the existing Payments Repository CAS claim on a unique synthetic Payment/fake terminal fence, is SIGKILLed after DB commit, and a fresh process uses the unchanged `TerminalPaymentService` and real PostgreSQL with forbidden mock outbound Sale to reject rearm and preserve the held fence. No new runtime context import, public contract, provider call, module owner, direct dependency, SCC/cycle, scanner allowance, `tools/architecture/context-baseline.json` adjustment, Prisma schema/migration, dependency, CI workflow or production Web path change. P1-A was **MACBOOK REAL POSTGRESQL VERIFIED** by operator output (one winner/one loser/repeat=0/cleanup=1; PR #2828 CI #7269/dev #7270 green); this new P1-B crash harness is not itself verified until later MacBook execution. Distinguish isolated child SIGKILL from real Nest API kill, and fake canonical NOT_FOUND from Clover merchant proof. Owner: `docs/payments/clover-pos-phase-plan.md` §P1-B and `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 P1-A real PostgreSQL CAS competition harness** is **LOCAL OPERATOR TEST AUTHORED / NOT EXECUTED / REVIEW PENDING / NO ARCHITECTURE GRAPH CHANGE** on `test/clover-c2c7-p1a-postgres-cas-contention` from `origin/dev@eb9a5b0c` (S4-D merged at `dev@9a209849`). The sole executable addition is `apps/api/test/manual/clover-s4-p1a-cas.cjs`, an explicit opt-in local macOS/loopback-PostgreSQL harness running the **existing Payments Prisma repository CAS** simultaneously from two independent Node worker processes against one uniquely tagged, auto-cleaned scratch Payment. No new business-context runtime import, cross-context edge, service/merchant behavior, database schema/migration, dependency, CI workflow, public contract, architecture scanner allowance, SCC or `tools/architecture/context-baseline.json` change. S4-A P0 MacBook Review/Merchant/log evidence was subsequently supplied and supports scoped P0 local PASS; P1-A has **no observed database test outcome** until the user executes the harness on the MacBook after approved delivery. Real process restart, Clover external device lease and Benefits lifecycle remain separate. Owner plan: `docs/payments/clover-pos-phase-plan.md` §P1-A; worklog: `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 S4-D restart / late canonical mock characterization** is **LOCAL TESTS AUTHORED / NOT RUN / REVIEW PENDING / NO GRAPH OR BASELINE CHANGE** on `test/clover-c2c7-s4d-restart-late-canonical-characterization` from `origin/dev@33b68810` (S4-C PR #2825 and CI #7263 / #7264 7/7 green). Payments tests use a persisted in-memory once-only 504 claim across fresh service instances and delayed canonical SUCCEEDED/DECLINED; POS orchestration tests repeated `RECOVER` without new Sale/Benefits RELEASE and one-time Order finalization when success arrives. These add **no runtime source**, new business-context imports, direct dependency, context cycle/SCC, public API, schema/migration/dependencies, scanner allowance, or `tools/architecture/context-baseline.json` change. Payments retains financial/terminal authority; Checkout/Orders/Benefits orchestration stays in its existing owner; browser state remains advisory. Not a real crash/PostgreSQL/Clover provider uniqueness acceptance. Owner plan: `docs/payments/clover-pos-phase-plan.md` S4-D; worklog: `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 S4-C offline/Welcome fail-closed characterization** is **LOCAL TESTS AUTHORED / NOT RUN / REVIEW PENDING / NO GRAPH OR BASELINE CHANGE** on `test/clover-c2c7-s4c-fault-safety-characterization` from merged `origin/dev@27bdb5a4`. Three scoped Payments application tests simulate a device `UNAVAILABLE`, a status query rejection, and a Welcome exception after once-only Payment replay claim. They verify no extra Sale, no premature Payment finality, no re-arm after claim and no forced terminal-fence completion. No payment runtime code, new module import, public contract, changed Payments/POS/Benefits ownership, cycle/SCC, scanner allowance, `tools/architecture/context-baseline.json`, Prisma/schema/migration/dependency or production Web Ecommerce change. This is Mock-only evidence, not real Compact offline/late outcome or PostgreSQL multi-process verification. See `docs/payments/clover-pos-phase-plan.md` §S4-C and `docs/architecture/modularization-worklog2.md` 2026-10-16 S4-C.

2026-10-16 **Clover Compact C-2C7 S4-B concurrent/duplicate retry characterization** is **LOCAL TESTS AUTHORED / NOT RUN / REVIEW PENDING / NO GRAPH OR BASELINE CHANGE** on `test/clover-c2c7-s4b-concurrency-characterization` from `origin/dev@12b21b61`. Two Payments tests characterize distinct Payment service instances sharing mocked payment/fence state and competing `FINALIZED -> RESERVED` Prisma CAS writes; one POS Web review regression verifies that the payment-uncertainty warning displays only before final Payment status. The isolated Web change conditionally hides a previously unconditional warning for final Payment statuses; no payment execution or owner changes, new cross-context runtime imports, public contracts, direct dependencies, scanner allowances, SCCs or `tools/architecture/context-baseline.json` change. Payments remains the sole owner of payment CAS, Clover terminal device fence and financial identity. POS/Orders/Benefits coordination, the protected Web Ecommerce execution and deployment are untouched. Neither real PostgreSQL concurrent-workers nor Compact external-device deduplication has been proven; CI and external verification remain pending. Owner plan: `docs/payments/clover-pos-phase-plan.md` §S4-A/B; worklog: `docs/architecture/modularization-worklog2.md`.

2026-10-16 **Clover Compact C-2C7 R2 Sandbox operator recovery CLOSEOUT** is **PR #2819 + mandatory idle-proof Hotfix PR #2820 MERGED / CI #7251 ALL SEVEN GREEN / USER-LOCAL MIGRATION APPLIED / MACBOOK SANDBOX RECOVERY VERIFIED / NORMAL SALE S1 STILL PENDING / NO NEW CONTEXT EDGE**. The original 504 Attempt was operator-attested unpaid (never Clover financial finality), with Payment and Checkout `FAILED`, both Benefits RELEASE checkpoints, original evidence preserved, Terminal Fence `FINALIZED` and exact cross-table identity checks passing in read-only local SQL. R2 was subsequently disabled; a later availability `UNKNOWN` was attributable to operator-confirmed unplugged Compact and cannot establish normal Sale readiness. No source or boundary change in this documentation-only update: Payments retains local financial/audit and Terminal ownership, orchestration retains Benefits coordination, and protected production Web Ecommerce remains unchanged. No new import, SCC, scanner allowance/baseline, Prisma/schema/migration, dependencies or deployment. Detailed acceptance/next one-fresh-Sale gate: `docs/payments/clover-pos-phase-plan.md` §C-2C7 and `docs/architecture/modularization-worklog2.md` (2026-10-16).

2026-10-15 **Clover Compact R2 explicit idle-evidence Hotfix** is **LOCAL SOURCE / REVIEW PENDING / NO PR OR CI / NO NEW CONTEXT EDGE**, branch `fix/clover-r2-explicit-idle-evidence` from `origin/dev@5c561946` (R2 PR #2819 merged; additive migration `20261015202242_add_terminal_sandbox_manual_recovery` committed and CI #7249 all green; user MacBook database applied/Prisma up to date). Existing Payments availability port gains a backwards-compatible raw-device-state-evidence marker; existing Clover transport annotates whether a state was really reported; R2 Payments application requires exact explicit idle/terminal identity before its operator claim and final fence completion. Legacy availability fallback, Orders/Benefits ownership, R1, live Ecommerce and payment/Terminal executions unchanged. No new boundary, direct import, architecture baseline allowance, SCC, schema/migration or dependency change. See `docs/payments/clover-pos-phase-plan.md` C-2C7 R2 safety hotfix and `docs/architecture/modularization-worklog2.md`.

2026-10-15 **Clover Compact C-2C7 R2** is **LOCAL SOURCE / USER REVIEW PENDING / MIGRATION REQUIRED / NO NEW CONTEXT GRAPH EDGE** on `feat/clover-c2c7-r2-sandbox-manual-recovery` from latest `origin/dev@edec60a0`. An opt-in, isolated MacBook Sandbox-only operator exception is implemented **inside Payments** with a dedicated application service, Payments-owned immutable audit model, and existing co-located Prisma persistence adapter. POS remains a guarded adapter, and the existing Checkout orchestration remains sole coordinator of Benefits-owned RELEASE and device-fence checkpoints. No Payments infrastructure exposure to POS, no new context owner/import allowance, SCC/cycle or architecture scanner baseline change, and protected Web Ecommerce traffic unaffected. This is a deliberate local operational conclusion distinct from canonical Clover 209 / Platform financial finality; original 504/NOT_FOUND alone remains unresolved. Code is non-promotable until user-local additive migration is generated/reviewed/merged; R2 real device verification pending. See `docs/payments/clover-pos-phase-plan.md` §R2 and `docs/architecture/modularization-worklog2.md`.

2026-10-15 Clover Compact **C-2C7 R1 original payment review** is **PR #2818 MERGED dev@edec60a0 / CI #7242 SEVEN GREEN / MACBOOK SANDBOX VERIFIED BY USER / NO GRAPH OR BASELINE CHANGE**. Existing device-authenticated POS API, Checkout Orchestration and Payments application support Store-scoped read-only saved-Attempt inspection plus explicit original-payment canonical recheck. The POS long-wait UI adds per-Attempt buttons and warns visibly when a new card attempt is fenced; no second Sale, new context edge, SCC, scanner allowance, Prisma/schema/migration, dependency, protected Web Ecommerce behavior, or financial finality policy change. Original 504 + canonical NOT_FOUND remains RECONCILING with persistent Fence and Benefits HOLD. R2 manual closure remains separately gated. See `docs/payments/clover-pos-phase-plan.md` §C-2C7 R1 and `docs/architecture/modularization-worklog2.md`.

2026-10-15 Clover Compact **C-2C7 T1 cancel HTTP body-validation hotfix** is **LOCAL SOURCE / REVIEW PENDING / NO NEW CI / NO GRAPH OR BASELINE CHANGE** on `fix/clover-c2c7-cancel-body-validation` from `origin/dev@54d3c34a`. The existing guarded POS orchestration HTTP adapter scopes its Zod parser to `@Body()`, not string `@Param('attemptId')`, while retaining the path/body identity check; a focused real Nest HTTP regression covers acceptance and validation rejection. The observed Sandbox T1 POST returned HTTP 400 before Clover cancel was sent; its original Sale financial finality is unverified and the test is blocked pending reviewed hotfix/CI/device retest. No new context edge, SCC, direct-import debt, scanner allowance, Prisma/schema/migration, business owner, Payments/Benefits/Clover protocol or production Web behavior changes. See `docs/payments/clover-pos-phase-plan.md` §C-2C7 T1 and `docs/architecture/modularization-worklog2.md`.

2026-10-15 Clover Compact **C-2C7 Slice B1+B2 operator cancellation** is **PR #2816 MERGED / USER MIGRATION REVIEWED / DEV CI #7237 ALL GREEN / SANDBOX T1 BLOCKED** on `feat/clover-c2c7-operator-cancel-finality` from `origin/dev@76934c84`. The Payments owner adds a device-scoped persistent operation fence through its own application-owned persistence port and Prisma infrastructure (not a new cross-context import), retains canonical PaymentTransaction and Platform v3 financial authority, and coordinates with the existing POS Checkout/Benefits orchestration through the existing Payments use case. Additive POS Web/WS cancellation checkpoint flags and session-only basket/member edit restoration do not change the 12-context direct-import graph, SCC/cycle count, allowlist or existing architecture scanner baseline. The previously required user-generated additive Prisma migration was reviewed and committed in `dev@54d3c34a`; CI #7237 passed all seven jobs including fresh database migration replay. The production Web Ecommerce branch remains unchanged. Compact Sandbox T1 acceptance is blocked by the separate HTTP validation defect above, with provider payment finality still unresolved. See `docs/payments/clover-pos-phase-plan.md` §C-2C7 Slice B and `docs/architecture/modularization-worklog2.md`.

2026-10-15 Clover Compact **C-2C7 Slice A 504 idle Welcome cleanup** is **PR #2815 MERGED / CI #7229 GREEN / NO GRAPH OR BASELINE CHANGE** on `feat/clover-c2c7-504-idle-welcome-cleanup` from latest `origin/dev`. Payments/Clover infrastructure alone accepts Sandbox-observed HTTP 200 empty device reads for *display-only* recovery after an original Sale 504, verifies IDLE with bounded polling, and serializes Sale/Welcome within a single API transport instance. Canonical v3, payment/Benefits finality, Orders, POS HTTP/realtime contracts, Web Ecommerce and one-time Sale replay remain unchanged. This does not provide cross-process terminal locking; multi-instance deployment requires a separate gate. Tests were not run locally; PR CI #7229 passed and post-merge Compact validation remains pending. Owner plan: `docs/payments/clover-pos-phase-plan.md` §C-2C7; worklog: `docs/architecture/modularization-worklog2.md`.


2026-10-13 Clover POS **C-2C5 Compact Sandbox acceptance readiness** is **DOCS-ONLY LOCAL / REAL DEVICE PENDING / NO GRAPH CHANGE** on `docs/clover-c2c5-compact-sandbox-acceptance`, based on merged `origin/dev@864ed8e0`. The controlled MacBook-isolated verification matrix checks original HTTP 504 + canonical NOT_FOUND, same-identity one-time recovery, actual device idle/Welcome, nonduplication, Benefits HOLD/RELEASE and restart/ambiguity cases. No application code, Prisma, runtime configuration, provider traffic, new context import, scanner baseline, allowance or SCC changes. See `docs/payments/clover-pos-phase-plan.md` C-2C5 and `docs/architecture/modularization-worklog2.md`.

2026-10-13 Clover POS **C-2C4 HTTP 504 original-Sale recovery** is **MERGED / PR #2811 / DEV `864ed8e0` / PR CI #7218 ALL SEVEN GREEN / NO SCHEMA, MIGRATION OR GRAPH CHANGE** from `feat/clover-c2c4-504-same-identity-resume`. Payments/Clover infrastructure records original 504 evidence, Payments application and existing Payments persistence owner atomically claim exactly one same-key replay, and the existing POS orchestration/guarded route exposes an additive manual recovery command and optional Web/realtime flag. No cross-context deep import, new dependency, import allowance, scanner baseline/SCC, protected Web Ecommerce behavior or Benefits ownership change. Device idle + Welcome and canonical recheck fail closed; focused API/Web tests passed in PR CI. Real-device Compact Sandbox acceptance remains pending. See `docs/payments/clover-pos-phase-plan.md` C-2C4 and `docs/architecture/modularization-worklog2.md`.

2026-10-13 Clover POS **C-2C3** is **MERGED / PR #2804 / CI #7201 ALL GREEN / DEV `9877dd82` / NO SCHEMA OR GRAPH CHANGE** on `feat/clover-c2c3-long-wait-ops-visibility` from dev `abc321ab`. Existing Payments Checkout persistence owns a bounded Store-scoped long-wait/benefits-release-review query; POS orchestration exposes an additive guarded read endpoint, consumed by a dedicated POS Web-only panel. The read does not mutate payment or Benefits truth and introduces no new direct context import, scanner baseline/allowance, SCC, database model, provider cutover or production Ecommerce behavior. Real Compact Sandbox acceptance and deployment remain pending; see `docs/payments/clover-pos-phase-plan.md` Gate C-2C3 and `docs/architecture/modularization-worklog2.md`.

2026-10-13 POS Clover **C-2C1/C-2C2** is **PR #2803 / FIXUP PENDING CI REVALIDATION / MIGRATION REQUIRED / INTENDED GRAPH BASELINE UNCHANGED**, on `feat/clover-c2c-cancel-benefits-release`. The payment-domain change distinguishes original Sale HTTP 209 from device cancel ACK, and the existing checkout orchestration coordinates Benefits-owned idempotent RELEASE ports with a durable pending checkpoint/recovery poll. CI #7196 flagged an added Payment→Runtime/Prisma import in the new processor; the fixup moves its persistence query to the pre-existing checkout persistence owner and removes the new import, without raising any direct-import allowance or graph baseline. Prisma receives one nullable checkpoint and an index. CI revalidation and Sandbox acceptance remain pending. See `docs/payments/clover-pos-phase-plan.md` §Gate C-2C and `docs/architecture/modularization-worklog2.md`.

2026-10-09 post-modularization Accounting **Provider Structural Correction SC-D** is **LOCAL IMPLEMENTED / USER REVIEW PENDING / NO PR / NO PRISMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE** on `feat/accounting-provider-structural-sc-d` from `origin/dev@c7ebdd69`. Accounting Provider owner supplies the audited two-line Fantuan structural proposal with stable evidence/source authority, Web uses read-only v2 added-line display and a two-stage human acknowledgement (before DRAFT and full-planHash before READY). Common A3 DELTA, Provider READY and immutable original source remain authoritative; v2 POST still blocked pending separately authorized controlled production verification. No context edge, direct-import allowance, scanner ceiling, SCC or baseline change. SC-C read expansion PR #2766 merged with CI #7104 green. See `docs/architecture/accounting-document-recognition-human-review-plan.md` §16.13D.

2026-10-09 post-modularization Accounting **Provider Structural Correction SC-C** is **LOCAL IMPLEMENTED / USER REVIEW PENDING / NO PR / NO PRISMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE** on `feat/accounting-provider-structural-sc-c` from `origin/dev@0503e15f`. The Accounting-owned current-effective typed decoder now supports persisted v1/v2 correction targets with exact schema/hash checks and effective/source provenance; Provider Adapter and correction facade/history can read v2 safely; Platform Analytics consumes verified corrected effective lines, while the Web fixed-line panel is read-only for v2 and historical structural repairs. POST for v2 remains fail-closed pending SC-D safe structural editor and controlled production verification. Registry `accounting.provider-correction-structural-v2.v1` captures the temporary dual-read compatibility and exit gate. No changed context direction, scanner import allowance, SCC, `tools/architecture/context-baseline.json`, journal owner or Common A3 dependency. See `docs/architecture/accounting-document-recognition-human-review-plan.md` §16.13C and correction worklog.

2026-10-09 post-modularization Accounting **Provider Structural Correction SC-B2** is **MERGED / PR #2765 / DEV `0503e15f` / CI #7100 GREEN / NO PRISMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE**, on `feat/accounting-provider-structural-sc-b2` from `origin/dev@49fe8ef5`. Within the existing Accounting Provider owner boundary, the v2 Adapter now accepts only two server-templated correction-owned Marketing Fee / Marketing Fee GST/HST additions for an immutable audited Fantuan historical Statement, with stable effective identities, explicit evidence provenance, original control-total-derived amounts, frozen 10 source lines, Provider READY reconciliation, and the existing Common A3 DELTA lifecycle. Common A3 and other module ownership remain unchanged. This adds no context edge, import allowance, scanner ceiling, SCC, schema/migration, dependency change or baseline update. SC-C v1/v2 latest-effective/facade/Analytics and SC-D UI remain a required deployment gate before any production v2 correction. Detailed plan: `docs/architecture/accounting-document-recognition-human-review-plan.md` §16.13B2; delivery entry: `docs/architecture/modularization-worklog-accounting-correction.md`.

2026-10-08 Runtime/Ops: user retired the uninstalled C5-B3 independent Launcher/signing/journal prototypes; no app-context graph change. GHCR image publishing and the existing release controller remain in scope.

2026-10-07 post-modularization Accounting **Posted Financial Correction Framework** is **A0 + A1 MERGED / PR #2715 / MERGE `2e172b33` / CI #6973 GREEN; A2 MERGED PR #2716 / MERGE `0b2fb5d0` / MIGRATION DEV `7764bc17` / CI #6978 GREEN; A3 MERGED PR #2717 / MERGE `5f892bb3` / CI #6981 GREEN; B1 MERGED PR #2718 / MERGE `9cf7b42e` / CI #6986 GREEN; B2 MERGED PR #2719 / MERGE `28d7410e` / CI #6989 GREEN / CONTROLLED PRODUCTION VERIFICATION PENDING; C1 MERGED PR #2720 / FINAL `69dce6c8` / DEV MERGE `0f5da028` / CI #6992 GREEN; C2 MERGED PR #2721 / FINAL `55aeefea` / DEV MERGE `64455251` / CI #6998 GREEN; D MERGED PR #2722 / FINAL `5229c6ae` / DEV MERGE `99d7c9c7` / CI #7003 GREEN; E1 CLOVER ORDERED COMPATIBILITY BRIDGE LOCAL IMPLEMENTED / USER REVIEW PENDING / NO PRISMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE**. A0-A3 own the immutable Journal guard, provider-neutral planning, persisted Correction authority and generic Serializable lifecycle. B1/B2 provide the Provider owner adapter and posted-record workflow while keeping Provider source/Human Review immutable; B2 production edit -> Preview -> READY -> POST verification remains pending as a separate gate. C1 stays wholly inside Accounting and owns typed historical v1/current v2 Expense correction authority without mutating confirmed Expense rows or calling the canonical Expense writer. C2 reuses the existing Accounting Expense vertical: one Expense-specific facade exposes A3+C1 current-effective/history/lifecycle, while the existing records query performs batched canonical-Journal and Correction-case reads to expose only complete posted authority to the Web. The dedicated `/accounting/expenses` correction panel preserves v1 document allocations and v2 split funding, freezes date/currency/source authority, renders compensating Delta/NOOP and immutable history, and uses full-planHash acknowledgement plus fresh-read UNKNOWN/no-retry POST handling. D adds one Accounting-internal correction read-model shared by Provider/Expense current-base and history reads, cuts Provider Platform Analytics to corrected current-effective Provider lines, and makes Expense records expose `originalPersisted` separately while their normal display/mutable filters use `currentEffective`. Journal-native Dashboard/P&L, Trial Balance and Balance Movement remain unchanged because original plus compensating Correction Journals already carry the financial effect; a second business-target overlay would double-count it. E1 stays wholly inside Accounting: one registered read-only compatibility bridge validates an immutable historical Clover fee-reclassification Journal and permits it only as the ordered baseline before later common Provider corrections; Opening Receivable, External Sale and Payroll reversal ownership remain unchanged. No External Channels implementation dependency, new direct-import allowance, scanner ceiling, public SCC, 12-context direction or `tools/architecture/context-baseline.json` change is introduced. Detailed plan/progress: `docs/architecture/accounting-document-recognition-human-review-plan.md` §16; worklog supplement: `docs/architecture/modularization-worklog-accounting-correction.md` (the primary worklog currently exceeds the workspace patch-size limit).

2026-10-04 post-modularization **CI / Image Build Performance** records **BATCHES 1–5 MERGED / PR #2694–2698 / LATEST DEV MERGE `feff02c8` / FINAL BATCH 5 PR CI #6911 GREEN (132s) / DEV PUSH CI #6912 GREEN (133s) / MAIN CI #6916 GREEN (128s) / PUBLISH #4 GREEN (204s); BATCH 6 PR #2700 / IMPLEMENTATION HEAD `7a655ebd` / CI #6919 GREEN (129s) / IMAGE CHECKS #5 GREEN (72s) / FINAL DOCUMENTATION HEAD CHECKS PENDING / NO MIGRATION / NO DEPENDENCY MANIFEST CHANGE / NO GRAPH OR BASELINE CHANGE**. Normal CI preserves all seven jobs, API discovery (486 suites / 2956 tests, same two skips), Web discovery (71 suites / 274 tests) and 13 journeys. Batch 5 cached independent image prerequisites, retained runtime packaging, and added path-targeted image smoke/measurement; its final checks and later immutable main-SHA publication passed. Batch 6 concurrently runs the unchanged API Nest and strict declaration programs after full lint and overlaps the unchanged E2E production Web build with browser/API preparation. Remote evidence rejected two selective pnpm 9 install forms because both still added all 1172 packages; the known full frozen workspace install is retained. PR image validation now imports only the published-image cache and skips its redundant full builder-cache export, while the immutable main publisher and release cache policy remain unchanged. CI #6919 recorded API static 92s, E2E 117s, API Jest 118s and Web 103s; image checks #5 passed API/Web runtime smokes in 72s versus 274s for the preceding cache-exporting trial. This is one warm-cache comparison, not a cold-build guarantee. Batch 6 does not change application source, check/test scope, manifests/versions/lockfile, image runtime contents, publishing/deployment contracts, source imports, ownership, direct-import debt/allowance, public SCC, compatibility, schema/migration, or machine baseline. The graph and authoritative direct-import counts remain unchanged. No main promotion or production deployment is made. Details: `docs/architecture/postmod-ci-performance.md`; main-worklog append limitation remains in `docs/architecture/modularization-worklog-ci-performance.md`.

Repository-wide modularization status as of 2026-09-19: **SOURCE / ARCHITECTURE COMPLETE / CLOSED** at `origin/dev@1b18fb00`. This closeout does not claim provider production cutover for UberEats or Clover, and it does not turn post-modularization product/reliability work into a new architecture Phase. Remaining provider gates and engineering/product follow-ups are tracked in `POST_MODULARIZATION_BACKLOG.md`.

2026-10-04 post-modularization **Operating / Availability History** is **HIST-B MERGED / PR #2689 / CI #6888 GREEN / squash `40fd2fd5`; HIST-C MERGED / PR #2690 / CI #6892 GREEN / squash `48e20534`; HIST-D LOCAL IMPLEMENTED / USER REVIEW PENDING / NO PRODUCTION DEPLOYMENT / NO LEGACY BACKFILL** from `origin/dev@48e20534`. HIST-B established idempotent forward-only Store/Catalog capture, full schedule versioning, atomic temporary-closure and MenuItem-unavailable intervals, duplicate-pause rejection, dedicated availability mutation and Store-local TEMP_TODAY_OFF. HIST-C implemented the owner history readers and Reporting-local adapters at the existing scanner-excluded `ReportsModule`, keeping `BusinessOperationsReportService` free of Store/Catalog/Prisma implementation imports; additive `GET /reports/business.operatingHistory` applies historical timezone/BusinessHour/Holiday versions, Store closure subtraction and MenuItem-unavailable intersection, returns explicit AVAILABLE/PARTIAL/UNAVAILABLE forward-only coverage, and exposes exact effective pause/item-unavailable intervals. HIST-D consumes that projection in the existing Sales Analytics daily explanatory table: it adds Operating time and Unavailable items, expandable pause/item details with second-level Store-local time segments, shared minute/hour formatting, and upgrades the existing operating-history coverage card. Browser code does no interval arithmetic. Existing context directions are unchanged; no scanner direct-import ceiling, SCC allowance, context baseline, schema/migration or Accounting authority change is introduced. Detailed plan: `docs/architecture/operating-availability-history.md`.

2026-10-04 post-modularization Deployment/GHCR **Slice B — production pull-only Compose cutover** is **PRODUCTION VERIFIED / CLOSED / PR #2684 / PR CI #6871 GREEN / MAIN `e411863a` / MAIN CI #6876 GREEN / PUBLISH-IMAGES #2 GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Production readiness gates and the first live cutover are complete: GHCR packages are Public; production `uname -m` is `x86_64`; published images are `linux/amd64`; production API + Uber worker now run the same immutable `ghcr.io/sanqin888/sanq-api:e411863a7e4c262a6ae125e39bd781dda63527d9` artifact and Web runs matching `sanq-web:e411863a7e4c262a6ae125e39bd781dda63527d9`. The operator pulled only `api ubereats-worker web`, recreated with `docker compose up -d --no-build`, and left PostgreSQL on the existing `postgres:15-alpine` container. Compose reported db/api/worker/web healthy; read-only Prisma verification found 199 migrations and `Database schema is up to date!`; API readiness, worker readiness, Web-local health, public Web health, public BFF -> API readiness, and public menu smoke all passed, ending with `Runtime readiness verification passed.` Production no longer builds API/Web application images locally; GHCR immutable SHA artifacts are now the verified production path.

2026-10-04 post-modularization Deployment/GHCR **Slice A — trusted image publishing foundation** is **MERGED / PR #2682 / CI #6865 GREEN / MAIN CI #6870 GREEN / PUBLISH-IMAGES #1 GREEN / FIRST ARTIFACTS VERIFIED / NO PRODUCTION CUTOVER / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. A dedicated `publish-images` workflow runs only after the authoritative `ci` workflow completes successfully for a `push` on `main`, checks out that exact validated `head_sha`, logs into GHCR with the repository-scoped `GITHUB_TOKEN` (`packages: write`), and builds/pushes API + Web images in isolated hosted-runner matrix jobs using the existing Dockerfiles. Images use only immutable full-commit-SHA tags (`ghcr.io/sanqin888/sanq-api:<sha>` and `ghcr.io/sanqin888/sanq-web:<sha>`), include OCI source/revision/version labels, and use scoped GitHub Actions Buildx caches. There is intentionally no mutable `latest`/`main` tag, no production deploy, no Prisma migration, and no source/architecture-context change. The first publish, package visibility and target VM architecture gates are now verified; Slice B owns the separate production pull-only Compose cutover.

2026-10-04 post-modularization Deployment/runtime-config **Slice 3 — Web Docker build-time config contraction** is **MERGED / CI #6863 GREEN / PR #2681 / MERGE `af4ba4dc` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. `apps/web/src` already has zero runtime `NEXT_PUBLIC_*` consumers after Slices 1-2; this slice removes the four stale Web Docker `ARG`/`ENV` browser-config inputs and the matching Compose `web.build.args`, leaving only environment-neutral application build inputs. Browser Maps and Clover configuration remain API-runtime supplied, and historical Phase documents are preserved as historical records rather than rewritten. No backend context edge, scanner allowance, SCC, Prisma/schema/migration or package change is introduced. This is the final prerequisite before GHCR image publishing foundation work.

2026-10-04 post-modularization Deployment/runtime-config **Slice 2 — Clover Web Ecommerce browser runtime config** is **MERGED / CI #6861 GREEN / PR #2680 / MERGE `2fb8ce5a` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. The existing Web payment-session read contract now additively returns a narrow `cloverClientConfig` containing only `CLOVER_WEB_PUBLIC_TOKEN`, existing `CLOVER_MERCHANT_ID`, and required HTTPS `CLOVER_WEB_SDK_URL`. Card / Apple Pay / Google Pay consume that runtime response instead of `NEXT_PUBLIC_CLOVER_*`; no Clover access token, webhook auth, Unified OAuth secret or Terminal configuration is exposed. The change stays entirely inside the existing Payments/Clover + Web adapter boundary and introduces no context edge, scanner allowance, SCC, Prisma/schema/migration or package change. Docker/Web build-arg contraction remains the next slice.

2026-10-04 post-modularization Deployment/runtime-config **Slice 1 — Store + Google Maps browser runtime config** is **MERGED / CI #6858 GREEN / PR #2679 / MERGE `90eb1e76` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Brand/Store owns additive `GET /public/web-config`, returning only configured Store stable ID/coordinates plus the dedicated browser-only `GOOGLE_MAPS_BROWSER_KEY`; the server geocoding `GOOGLE_MAPS_API_KEY` remains separate. Web removes build-time Maps/Store-coordinate reads, consumes the same-origin runtime contract through a cached adapter, uses StoreConfig coordinates for delivery distance and autocomplete bias, and fails closed rather than falling back to hard-coded Store coordinates. This reuses the existing Web -> Brand/Store HTTP direction and introduces no backend context edge, scanner allowance, SCC, Prisma/schema/migration or package change. Clover runtime config and Docker build-arg contraction remain later slices.

2026-10-03 post-modularization Admin Data **DATA-A — Store-scoped canonical Sales + Admin Data context foundation** is **MERGED / CI #6817 GREEN / PR #2667 / MERGE `ff1d7a41` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Accounting keeps canonical Journal Sales authority and extends only the existing `GET /accounting/report/sales` read contract with optional explicit `storeStableId`; omitted/blank Store preserves configured-Store behavior. Admin/Web adds per-navigation-item Store-context metadata so Store-scoped Business/Sales analysis can preserve `?store=` without incorrectly making future whole-ledger Management P&L Store-scoped. The existing Accounting -> Brand/Store public configuration dependency is reused; no context edge, direct-import allowance, scanner ceiling, SCC, package dependency or `tools/architecture/context-baseline.json` change is introduced. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **DATA-B1 — Weather History foundation** is **MERGED / PR #2668 / SQUASH `37ac9c56` / CI #6822 GREEN / MIGRATION `7934d875` REVIEWED + APPLIED / PRODUCTION VERIFIED / NO NEW DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Reporting adds a narrow Store-location/jurisdiction seam over the existing Brand/Store public config reader, Reporting-owned Weather provider/persistence/DB ports, a Meteostat Hourly Point adapter, a Weather History store and additive authenticated `GET /reports/weather-history`. The actual `PrismaService` binding is confined to the already scanner-excluded `ReportsModule` composition root, while `WeatherHistoryService` and `WeatherHistoryStore` remain free of Store/Prisma/HTTP implementation imports; stable historical rows are cached, recent/degraded rows refresh under bounded policy, provider failure is fail-soft/negatively cached, and source attribution is explicit. The new `ReportingWeatherDailyFact` table is additive and keyed by `(storeStableId, localDate)`, snapshotting timezone/coordinates without an internal Store UUID relation. User-generated migration `20261003185132_add_reporting_weather_daily_facts` contains only CREATE TABLE, composite primary key and two indexes, with no existing-table mutation. The existing conceptual `accounting-reporting-analytics -> brand-store` read direction is reused only at the already-excluded `ReportsModule` composition root; no new context edge, direct-import allowance, scanner ceiling, SCC, package dependency or `tools/architecture/context-baseline.json` change is introduced. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **DATA-B2 — Calendar / Holiday Context foundation** is **MERGED / PR #2669 / FINAL HEAD `3484dfe1` / CI #6826 GREEN / SQUASH `56f35b0c` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Reporting reuses the existing narrow Store location/jurisdiction contract to deterministically classify Ontario ESA public holidays and Friday/Monday three-day long-weekend spans through additive authenticated `GET /reports/calendar-context`. The Calendar service/rule engine contains no Prisma, external HTTP/provider, Store implementation import, package dependency or persisted state. Mutable Store schedule holidays remain separate under `CURRENT_CONFIGURATION_ONLY`; unsupported jurisdictions are fail-visible rather than treated as no-holiday data. The existing conceptual `accounting-reporting-analytics -> brand-store` read direction is reused; no context edge, direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change is introduced. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **DATA-C — Admin Sales Analytics** is **MERGED / PR #2670 / FINAL HEAD `ebe02b93` / CI #6829 GREEN / SQUASH `d748327f` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Web/Admin adds Store-scoped `/admin/reports/sales` and composes existing authenticated owner APIs only: canonical Accounting Sales provides all financial amounts while Business Operations, Weather and Calendar contribute operational/explanatory context. Canonical Sales browser DTOs live in a shared Web contract and existing Accounting consumers re-export them without API-shape change. Store/timezone/range identity is fail-visible; Weather/Calendar request failures degrade context only. The approved 7/30/90 + single-day navigation uses Store-local Today and canonical Journal/Orders owner evidence before enabling the next-day arrow. This is adapter/presentation composition only: no backend context edge, Prisma/schema/migration, package dependency, direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change is introduced. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **DATA-D — Admin Management P&L** is **MERGED / PR #2671 / FINAL HEAD `8b9d23b0` / CI #6832 GREEN / SQUASH `b5acbf09` / PRODUCTION VERIFIED / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Web/Admin adds whole-business / whole-ledger `/admin/reports/management` and consumes only existing Accounting-owned `/accounting/report/pnl` and `/accounting/report/cashflow` reads plus the existing Management PDF/CSV exports. The Data navigation item has no Store-context preservation, AdminShell therefore hides the Store selector, residual `?store=` is ignored, and no `storeStableId` is sent. Management P&L/Cash Movement browser DTOs and the existing business-timezone-safe report-date utility are shared at the Web layer while Accounting keeps compatibility re-exports. No backend context edge, Prisma/schema/migration, Journal/report arithmetic change, package dependency, direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change is introduced. The original Accounting Management compatibility presentation was retained through DATA-E and then successfully contracted by production-verified DATA-F while the Accounting owner contracts remained intact. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **DATA-E — Production verification** is **PRODUCTION VERIFIED / CLOSED / NO GRAPH OR BASELINE CHANGE** against deployed `main@f91b4bce`. Weather persistence/provider recovery and whole-ledger Admin Management P&L are verified; the operator verified Admin versus Accounting Sales parity for 2026-09-27..2026-10-03 on Net Sales Revenue, Channel Contribution and Discounts, while production logs show the matching Store-scoped and Accounting owner requests returning 200. Store-local single-day and 30-day paths are exercised and prior 90-day use was exercised during Weather recovery. Production has one active Store, so Store switching is N/A. The deterministic CA-ON Calendar path is accepted from deployed runtime plus ruleset/CI evidence, and the frozen Admin/Accounting role boundaries remain unchanged. This verification introduced no source dependency or graph change and unblocks DATA-F. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-03 post-modularization Admin Data **Sales commercial-item mix follow-up** is **MERGED / PR #2676 / FINAL HEAD `51e8fb29` / CI #6849 GREEN / SQUASH `90308226` / DEPLOYED / PRODUCTION VERIFIED / NO MIGRATION / NO NEW DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Sales Analytics displays all current non-zero commercial food-item rows rather than a Web-only Top-8 and excludes canonical Catalog `MenuItem.itemKind=BEVERAGE` through the already-authorized Reporting-to-Catalog read direction. The operator verified the production UI after deployment. Business Overview remains unchanged; no scanner allowance, SCC or architecture baseline changes.

2026-10-03 post-modularization Admin Data **DATA-F — Accounting UI contraction** is **MERGED / PR #2677 / CI #6851 GREEN / SQUASH `86057bbf` / DEPLOYED / PRODUCTION VERIFIED / CLOSED / NO MIGRATION / NO DEPENDENCY / NO BACKEND CONTRACT / NO GRAPH OR BASELINE CHANGE**. This is a Web presentation contraction only: Accounting Sales is reframed as Sales Accounting and removes duplicated management comparisons/trends/share/contribution presentation while retaining canonical Sales reconciliation reads; Accounting Reports removes Management P&L/Cash Movement presentation and keeps Trial Balance, Balance Movement, Journal drill-through and statement exports. Accounting-owned Sales/P&L/Cash Movement APIs and shared DTO contracts remain intact for Admin consumers, and the ADMIN/ACCOUNTANT surface matrix is unchanged. Post-deploy verification confirmed the relevant Admin/Accounting UIs were normal, Store-scoped Admin Sales and Accounting Sales owner requests returned 200, whole-ledger P&L/Cash Movement returned 200, Trial Balance returned 200, all Compose services were healthy, and no new API/Web errors appeared. The full Admin Data Sales Analytics + Management P&L migration is therefore closed; no DATA-G is planned. Detailed plan: `docs/archive/architecture/admin-data-sales-management-analytics.md`.

2026-10-02 post-modularization Accounting **External Sales Slice A — Authority / Contracts / invariants** is **MERGED / CI #6771 GREEN / PR #2654 / MERGE `26e9b15a` / NO PRISMA / NO MIGRATION / NO RUNTIME CUTOVER / NO GRAPH OR BASELINE CHANGE**. The source is entirely Accounting-local: framework/persistence-neutral External Sale and Settlement contracts plus pure normalization/posting-draft policy and focused regressions. Sales classifications are data-driven; negotiated quantity/unit/unit-price facts do not read Catalog/POS pricing; every Sale draft recognizes Accounts Receivable and later Settlement drafts clear receivables through generic explicitly selected Accounting-account components. No Orders/Payments/Catalog/POS/External-Channels implementation import, controller/module route, Sales Analytics cutover, Prisma enum/model, package dependency, direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change was introduced.

2026-10-02 post-modularization Accounting **External Sales Slice B1 — Persistence Foundation** is **MERGED / PR #2655 / MERGE `d3e86921` / SOURCE CI #6773 GREEN / MIGRATION `dc960d6d` REVIEWED / MIGRATION CI #6775 GREEN / NO RUNTIME CUTOVER / NO GRAPH OR BASELINE CHANGE**. The committed B1 migration is additive-only and fresh committed-migration replay passed Browser E2E. Existing controller/module wiring, canonical Sales Analytics whitelist, CoA stable IDs, dependency directions, scanner ceilings, SCC and `tools/architecture/context-baseline.json` remain unchanged.

2026-10-02 post-modularization Accounting **External Sales Slice B2 — CoA Foundation / Commission Normalization** is **MERGED / PR #2656 / FINAL HEAD `cf6e7cd5` / MERGE `4ce9c6aa` / CI #6777 GREEN / MIGRATION REPLAY VERIFIED / NO GRAPH OR BASELINE CHANGE**. B2 stays entirely inside Accounting: canonical AR is added to the default CoA and the existing provider-specific commission stable ID is generalized in place; current provider/reporting/Web consumers move to the new ID while provider analytics semantics remain provider-specific. No new context edge, package dependency, direct-import allowance, scanner ceiling, SCC, controller/module route or External Sales Analytics source cutover is introduced. Under the user's explicit one-migration authorization, data-only migration `20261003002800_accounting_external_sales_b2_coa_normalization` preserves the legacy commission UUID, fails closed on conflicts, inserts AR, performs no Journal mutation/backfill/DROP, and is added to the existing explicit CoA migration-seed guard without weakening it. Detailed plan: `docs/architecture/accounting-external-sales-plan.md`.

2026-10-02 post-modularization Accounting **External Sales Slice C1 — Sale Recognition Write Authority** is **MERGED / PR #2657 / FINAL HEAD `ebb13b22` / MERGE `d412f4be` / CI #6780 GREEN / NO MIGRATION / NO SALES ANALYTICS CUTOVER / NO GRAPH OR BASELINE CHANGE**. C1 remains wholly inside Accounting and activates one vertical `POST /accounting/external-sales` transport plus an Accounting-owned source-fact service and Journal authority. It reuses the existing Accounting Journal writer, Serializable transaction helper, period policy and audit writer; no new context edge, package dependency, direct-import allowance, scanner ceiling, SCC or architecture baseline change is introduced. Settlement/reversal and Sales Analytics remain inactive. Detailed plan: `docs/architecture/accounting-external-sales-plan.md`.

2026-10-02 post-modularization Accounting **External Sales Slice C2 — Settlement Write Authority** is **MERGED / PR #2658 / FINAL HEAD `96179a8c` / MERGE `c81e13bb` / CI #6784 GREEN / NO MIGRATION / NO SALES ANALYTICS CUTOVER / NO GRAPH OR BASELINE CHANGE**. C2 stays wholly inside Accounting and activates `POST /accounting/external-sales/settlements` plus an Accounting-owned Settlement service and purpose-specific Journal authority. It reuses B1 persistence, Journal/Serializable/period/audit/CoA/reporting seams; original Sale Journal AR debit is receivable authority and live allocations are frozen/rechecked to prevent over-settlement. No new context edge, package dependency, direct-import allowance, scanner ceiling, SCC or architecture baseline change is introduced. Detailed plan: `docs/architecture/accounting-external-sales-plan.md`.

2026-10-02 post-modularization Accounting **External Sales Slice C3 — Reversal / Correction** is **MERGED / PR #2659 / FINAL HEAD `2b7ecef8` / MERGE `3a75c77a` / CI #6788 GREEN / NO MIGRATION / NO SALES ANALYTICS CUTOVER / NO GRAPH OR BASELINE CHANGE**. C3 remains wholly inside Accounting: two reversal routes call an Accounting-owned reversal service and exact-inverse Journal authority; correction reuses the existing Sale/Settlement create services with the B1 one-to-one replacement relations. No business-owner import or new context direction is introduced. Reversal freezes the stored original Journal and swaps debit/credit; Sale reversal requires Settlement reversal first; replacement predecessors must be fully reversed with live reversal Journal anchors. Reversal and replacement Journals use existing ADJUSTMENT period semantics while ordinary writes remain STANDARD. No Prisma/migration, package dependency, scanner ceiling, SCC or architecture baseline change is required; Sales Analytics remains inactive until D. Detailed plan: `docs/architecture/accounting-external-sales-plan.md`.

2026-10-02 post-modularization Accounting **External Sales Slice D — Sales Analytics projection** is **MERGED / PR #2660 / FINAL HEAD `9df694f4` / MERGE `1198ed52` / CI #6792 GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Canonical Journal remains monetary authority; only Sale recognition/reversal enter Sales, Settlement sources remain excluded, and the narrow Web change was compatibility-only contract/label synchronization.

2026-10-03 post-modularization Accounting **External Sales Slice E — Web operator workflow** is **MERGED / PR #2661 / FINAL HEAD `995c727d` / MERGE `99ea990b` / CI #6797 GREEN / NO MIGRATION / NO NEW CONTEXT EDGE / NO GRAPH OR BASELINE CHANGE**. Accounting adds only internal-owner additive GET read contracts for External Sale/Settlement history/detail/form options; the existing Accounting -> Brand/Store public config dependency is reused for configured Store scope. Canonical Sale/Settlement/reversal Journal anchors, Settlement allocation-to-AR reconciliation and outstanding AR are resolved in Accounting. Web remains an adapter and receives already-authorized account options, so no business-owner direction, package dependency, scanner allowance, SCC or `tools/architecture/context-baseline.json` change is introduced.

2026-10-05 post-modularization Accounting **External Sales Slice F — Post-start historical reconstruction** is **MERGED / PR #2701 / FINAL HEAD `9b5a1226` / MERGE `23f4f526` / CI #6924 GREEN / NO MIGRATION / NO DEPENDENCY / NO NEW CONTEXT EDGE / NO GRAPH OR BASELINE CHANGE**. Accounting reuses confirmed OTHER_DOCUMENT XLSX artifacts plus the existing tabular-preview capability to parse/reconcile SanQ Customer Statements, emits a reviewed SHA-256 planHash, and executes only through the existing C1 canonical Sale/Journal authority with an atomic evidence link. Pre-`2026-06-01` evidence is blocked for Slice G Opening Balance rather than moved into June revenue; non-zero Paid Amount is blocked until settlement evidence exists. Web remains a thin preview/execute adapter and owns no Journal or GL allowlist.

2026-10-05 post-modularization Accounting **External Sales Slice G1 — Opening Receivable Foundation** is **MERGED / SOURCE PR #2702 / MERGE `39a4b402` / SOURCE CI #6928 GREEN / MIGRATION `20261005145529_accounting_opening_receivable_g1_foundation` REVIEWED / DEV `3399c93e` / CI #6930 GREEN / NO DEPENDENCY / NO NEW CONTEXT EDGE / NO GRAPH OR BASELINE CHANGE / PRODUCTION DEPLOYMENT PENDING**. G1 adds an Accounting-owned `AccountingOpeningReceivable` source fact plus dedicated `OPENING_BALANCE` Journal authority. Opening date is frozen to configured `accountingStartDate`; posting is only `Dr Accounts Receivable / Cr Opening Balance Equity`, so no June Sales/HST/P&L authority is created. Persistence + Journal anchor + audit are atomic; generic Journal creation rejects the opening-receivable source type. The user-generated migration is additive-only and fresh committed-migration replay passed CI #6930. Existing External Sale/Settlement tables and C1/C2 allocation semantics remain unchanged.

2026-10-05 post-modularization Accounting **External Sales Slice G2 — Opening Receivable Settlement** is **MERGED / SOURCE PR #2704 / MERGE `2019caf9` / SOURCE CI #6934 GREEN / MIGRATION `20261005165144_accounting_opening_receivable_settlement_g2` REVIEWED ADDITIVE-ONLY / DEV `5c5d21ae` / CI #6936 GREEN / NO DEPENDENCY / NO NEW CONTEXT EDGE / NO GRAPH OR BASELINE CHANGE / PRODUCTION DEPLOYMENT PENDING**. G2 remains wholly inside Accounting: it adds dedicated `AccountingOpeningReceivableSettlement` persistence and `accounting.opening_receivable_settlement.v1` authority, derives opening AR and prior collections from live canonical Journals, posts only explicit active-CAD BANK/CASH collection as `Dr collection asset / Cr Accounts Receivable`, and rechecks outstanding inside the existing Serializable write pattern. External Sale C2 allocation persistence remains hard-bound to non-null `externalSaleId` and is not generalized. The user-generated migration is additive-only and committed-migration replay passed CI #6936.

2026-10-05 post-modularization Accounting **External Sales Slice G3 — Opening Receivable Reversal / Correction + Web** is **MERGED / SOURCE PR #2705 / MERGE `343d1c13` / SOURCE CI #6940 GREEN / MIGRATION `20261005185654_accounting_opening_receivable_g3_reversal_web` REVIEWED ADDITIVE-ONLY / DEV `1560e12a` / CI #6942 GREEN / NO DEPENDENCY / NO NEW CONTEXT EDGE / NO GRAPH OR BASELINE CHANGE / PRODUCTION DEPLOYMENT PENDING**. G3 remains inside the existing Accounting owner and Web adapter boundary: dedicated G1/G2 reversal source facts feed exact-inverse MANUAL ADJUSTMENT Journals; one-to-one self-replacement lineage supports immutable correction; canonical Opening AR reads/outstanding ignore only settlements whose reversal evidence and inverse Journal are complete; Opening AR reversal requires all G2 settlements to be reversed first. Web receives configured Store plus active-CAD BANK/CASH options from Accounting and owns no Journal or GL allowlist. G1/G2 frozen v1 source facts remain unchanged and External Sale C2 remains non-polymorphic. The final user-generated migration contains only nullable reversal metadata, self-replacement FKs/uniques/indexes, and fresh committed-migration replay passed CI #6942.

2026-10-05 post-modularization Accounting **External Sales Slice H — Closeout / Production Verification readiness** is **READINESS AUDIT COMPLETE / PRODUCTION PROMOTION AUTHORIZATION REQUIRED / NOT DEPLOYED / NOT PRODUCTION VERIFIED / NO GRAPH OR BASELINE CHANGE**. H introduces no new source dependency or context direction. Production currently runs pre-H state: repository `main@feff02c8`, API/Web image `554997d743197cf9c2a9c96714e5c600f1d337aa`, latest applied migration `20261004131125_add_operating_availability_history`, zero External Sales facts/Journals, zero Accounting period closes, and no Opening Receivable tables yet. Promotion must use the normal dev-to-main gate, then separately authorized additive migrations and runtime rollout. Final active verification must cover both External Sale C/E lifecycle and Opening Receivable G1-G3 lifecycle; historical reconstruction has one real pre-start April XLSX candidate but no authentic post-start Customer Statement XLSX today. Detailed operational matrix is frozen in `docs/architecture/accounting-external-sales-plan.md`.

2026-09-30 post-modularization Accounting / External Channels **Uber Financial Report Registry — State-Driven Reconciliation Contraction** is **MERGED / CI #6637 GREEN / PR #2612 / MERGE `271f4979` / PRODUCTION FINANCIAL VERIFICATION DEFERRED UNTIL UBER PRODUCTION ACCESS + REAL REPORT CONTENT / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Accounting no longer requires a global latest-200 IMPORTED report scan to recover partial Payment Details / Finance Summary reconciliation. It enumerates unresolved READY work only and passes an anchor `reportStableId` through the existing `UberEatsReportingPort`; External Channels resolves the anchor's owner-private normalized Store UUID set and period, then returns all exact `READY | IMPORTED` Payment/Finance candidates without a history `take` limit. `storeUuids` remains absent from the public contract, duplicate candidates remain fail-closed rather than latest-wins, IMPORTED stays terminal evidence and existing request window/idempotency/webhook/artifact/parser/U-FR1C/Journal authority remain unchanged. The existing Accounting -> External Channels public direction is reused; no direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change is introduced. Uber GTS confirmed on 2026-09-27 that the Production Access request was escalated to its internal approval team and that webhook HTTP-200 evidence was forwarded for further review; the 2026-09-30 Production App dashboard still showed its longstanding pending state with `Last Updated On 2026-08-03`, so the dashboard is not treated as evidence of the internal approval's progress. Real payout reconciliation remains event-triggered after Production Access and non-empty production reports. Detailed work-package record: `docs/architecture/postmod-uber-financial-report-registry.md`.

2026-09-30 post-modularization **Admin Marketing Overview MKT-A owner facts foundation** is **MERGED / CI #6675 GREEN / PR #2624 / MERGE `77f4515e` / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Catalog/Pricing/Offers remains campaign-lifecycle owner and additively exposes stable Marketing campaign facts plus Coupon-instance -> CouponProgram stable attribution; Orders remains sale/usage-fact owner and additively exposes normalized per-`(activity, Order)` marketing usage facts for Daily Special, automatic promotions, Coupons and loyalty multipliers. The final CI-preserving implementation keeps raw `promotionSnapshot` private, uses Daily-Special OrderItem fallback for pre-snapshot use/quantity evidence, reuses the existing Orders financial sale reader for associated merchandise-sales evidence, keeps Offers off Catalog Prisma delegates and reuses the existing CatalogAdmin persistence owner for the narrow Marketing item-subject seam. `CouponProgram.usedCount` is explicitly not accepted as authority. MKT-A introduced no Reporting consumer or new conceptual graph direction and left `tools/architecture/context-baseline.json` unchanged. Detailed plan: `docs/archive/architecture/admin-marketing-overview.md`.

2026-09-30 post-modularization **Admin Marketing Overview MKT-B Reporting projection** is **MERGED / CI #6678 GREEN / PR #2625 / MERGE `5edbb9d2` / ADDITIVE HTTP CONTRACT / AUTHORIZED READ DIRECTION / NO MIGRATION / NO DEPENDENCY / NO SCANNER-BASELINE CHANGE**. Reporting owns Marketing-specific campaign/usage query ports plus the aggregate projection; the registered `ReportsModule` composition root adapts the MKT-A Orders and Offers public facts and reuses the existing Store operating-context/timezone seam. This activates the user-authorized conceptual `accounting-reporting-analytics -> catalog-pricing-offers` read direction while owner imports remain confined to the already excluded composition root; no direct-import ceiling increase or SCC allowance is added. The additive `GET /reports/marketing?storeStableId=` reads current-quarter usage once, derives Store-local Today / 7d / Month / Quarter in memory, maps Coupon instances to CouponPrograms before aggregation, deduplicates associated sales per campaign+Order and exposes explicit metric coverage including historical Daily Special discount gaps. Final CI #6678 passed Architecture, API/Web lint/build/strict/tests, Browser E2E, printer-agent and Windows-workstation; the scanner direct-import table remains unchanged.

2026-09-30 post-modularization **Admin Marketing Overview MKT-C Admin base cutover** is **MERGED / CI #6680 GREEN / PR #2626 / MERGE `f06843b0` / WEB-ONLY / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Web replaces the redundant `/admin/promotions` navigation landing page with a Store-scoped Marketing Overview that consumes the existing MKT-B Reporting HTTP contract through the canonical browser API adapter. It renders current campaign use counts for Today / 7d / Month / Quarter, preserves explicit AdminShell `?store=` context and links each campaign back to its existing lifecycle workspace. CI #6680 passed Architecture, API/Web lint/build/strict/tests, Browser E2E, printer-agent and Windows-workstation. This is a UI consumer cutover only and introduced no new 12-context edge, direct-import allowance, scanner baseline, SCC, API route, persistence, dependency, Accounting/payment/print/provider behavior.

2026-09-30 post-modularization **Admin Marketing Overview MKT-D performance metric presentation** is **MERGED / CI #6682 GREEN / PR #2627 / MERGE `2d250360` / WEB-ONLY / PRODUCTION READ-ONLY RECONCILED / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. A fresh bounded production read-only reconciliation re-confirmed current-quarter Automatic Promotion at 5 uses / 5 units / 2,995c discount / 10,458c associated sales, Coupon at 3 / 4 / 1,100c / 3,565c, and Daily Special at 170 uses / 207 units / 235,024c associated sales. Daily Special exact discount evidence covers only 1/170 uses and 150c; associated sales resolves from 40 immutable financial-sale facts plus 130 legacy current-order facts. Web renders the unchanged MKT-B affected-item, discount and associated-sales fields per window with COMPLETE/PARTIAL/UNAVAILABLE/NOT_APPLICABLE and immutable-vs-legacy evidence. PARTIAL is explicitly a covered subtotal and associated sales remains explicitly non-additive across campaigns. CI #6682 passed all required jobs. MKT-A through MKT-D source scope is complete; production UI verification is not yet claimed. No API, persistence, dependency or architecture edge changes are introduced.

2026-10-01 post-modularization **Admin Marketing Overview MKT-E trailing-window correction + Daily Special stable display identity** is **MERGED / CI #6733 GREEN / PR #2643 / MERGE `3846fbd7` / AUTHORIZED HTTP CONTRACT CUTOVER / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Production read-only inspection showed Daily Special history exists back to 2026-02-18 and all 361 observed Daily-Special OrderItem rows retain `dailySpecialStableId`; the apparent deployment-only history was instead caused by MKT-B starting owner reads at the current-quarter boundary, which on 2026-10-01 truncated the trailing-7-day view to the first day of Q4. Reporting now exposes only Today / 7d / 30d / 90d windows, selects the earliest returned-window boundary for the owner read, deletes the old `month` / `quarter` fields plus quarter-only coverage, and accepts that already-open stale Admin/PWA bundles may require a refresh after deployment. The Admin UI uses 90-day unattributed-Coupon coverage and labels Daily Special rows by stable weekday slot while showing the currently configured dish as secondary text. Ownership remains unchanged: Orders still owns usage facts, Offers owns Daily Special lifecycle/configuration, Reporting owns aggregation, and Web owns presentation. No direct-import ceiling, SCC, scanner allowance, context edge or `tools/architecture/context-baseline.json` change is introduced. Detailed record: `docs/archive/architecture/admin-marketing-overview.md`.

2026-10-01 post-modularization **Admin Marketing Overview MKT-F Daily Special parent grouping** is **MERGED / PR #2644 / FINAL HEAD `0ca96b20` / CI #6735 GREEN / SQUASH `087cbb06` / DEPLOYED / PRODUCTION VERIFIED / CLOSED / WEB-ONLY / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Web presents all active Daily Special weekday slots as one top-level `每日特价 / Daily Special` campaign with aggregated Today / 7d / 30d / 90d metrics and a collapsed-by-default expandable second-level list for Monday-through-Sunday slot statistics and current dish labels. Reporting/Orders/Offers contracts and stable IDs are unchanged; the grouping is presentation-only. The visible ongoing-campaign count counts Daily Special once. The oversized Marketing Overview client was decomposition-reviewed and table/metric/grouping logic is extracted into `MarketingOverviewCampaignTable.tsx`, returning the page client to data loading/composition responsibility. Repository history confirms `087cbb06` is already in current production ancestry. Production verification completed on 2026-10-04 when operator use generated three Store-scoped `/reports/marketing` requests, all 200, with no API/Web errors in the same window and all Compose services healthy. MKT-A through MKT-F are therefore closed; no MKT-G is planned. No context edge, direct-import allowance, scanner ceiling, SCC, API route, persistence, package, Accounting, payment, print, provider, or `tools/architecture/context-baseline.json` change is introduced. Detailed record: `docs/archive/architecture/admin-marketing-overview.md`.

2026-10-01 post-modularization §7.3 **API TypeScript strictness Slice 1** is **MERGED / CI #6688 GREEN / PR #2629 / MERGE `cf39b5ce` / `strictBindCallApply=true` / NO GRAPH OR BASELINE CHANGE**. Slice 2 is **MERGED / CI #6690 GREEN / PR #2630 / MERGE `97277b6e` / `noFallthroughCasesInSwitch=true` / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. Slice 3 is **MERGED / CI #6694 GREEN / PR #2631 / MERGE `8fd2d8bf` / `noImplicitAny=true` / `@types/ws` TYPE-DECLARATION DEVDEPENDENCY / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 4** is **MERGED / CI #6698 GREEN / PR #2632 / MERGE `b86e4354` / `useUnknownInCatchVariables=true` / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 5** is **MERGED / CI #6701 GREEN / PR #2633 / MERGE `31093556` / `noImplicitThis=true` / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 6** is **MERGED / CI #6704 GREEN / PR #2634 / MERGE `3aa51dd0` / `alwaysStrict=true` / CONFIG-ONLY / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 7** is **MERGED / CI #6707 GREEN / PR #2635 / MERGE `e4b01345` / `strictBuiltinIteratorReturn=true` / CONFIG-ONLY / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 8** is **MERGED / CI #6712 GREEN / PR #2636 / MERGE `fe08093a` / `strictPropertyInitialization=true` / FOUR NARROW DEFINITE-ASSIGNMENT FIXES / SCANNER SYNTAX FIX / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 9** is **MERGED / CI #6715 GREEN / PR #2637 / MERGE `b93f2ffd` / `strictFunctionTypes=true` / CONFIG-ONLY / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. §7.3 **Slice 10** is **MERGED / FINAL CI #6718 GREEN / PR #2638 / MERGE `63e32160` / `strict=true` / CURRENT-SEMANTICS UMBRELLA CLOSURE / CONFIG-ONLY / NO SOURCE WORKAROUND / NO GRAPH OR BASELINE CHANGE**. §7.3 **API TypeScript strictness is CLOSED**; the API is full strict under the current TypeScript 5.9.3 compiler, and this closeout introduces no graph or baseline change. Fresh review from `origin/dev@b93f2ffd` confirms the API is on TypeScript 5.9.3 and already has every current `strict` constituent explicitly enabled: `strictNullChecks`, `noImplicitAny`, `strictBindCallApply`, `useUnknownInCatchVariables`, `noImplicitThis`, `alwaysStrict`, `strictBuiltinIteratorReturn`, `strictPropertyInitialization`, and `strictFunctionTypes`. Slice 10 adds only `strict=true` while retaining those explicit flags as audit evidence. This is a current-semantics umbrella closure, not a new module/public-contract/runtime rule; future TypeScript upgrades may add new `strict` umbrella checks and must handle them in the upgrade change. No context edge, direct-import debt, scanner allowance, SCC, provider/payment/Accounting semantics, or `tools/architecture/context-baseline.json` change is introduced. Detailed record: `docs/archive/architecture/postmod-api-typescript-strictness.md`.

2026-10-02 Post-Modularization §3.2 **Backup / Recovery Drill** is **PRODUCTION VERIFIED / CLOSED / PR #2641 / MERGE `52dfced9` / CI #6726 GREEN / OFF-VM CRYPT ESCROW VERIFIED / PRIVATE-KEY RECOVERY VERIFIED / NO GRAPH OR BASELINE CHANGE**. The work remains entirely inside Runtime/Data/CI/Ops: the repository versions the production backup script, unprivileged systemd service contract, one fixed root-only Nginx/SSL helper, its narrow sudoers grant, CI safety characterization, and recovery runbooks. The isolated drill proved PostgreSQL logical restore, uploads-current/history recovery, encrypted config recovery and integrity checks; production remediation then proved an independently recovered encrypted Nginx archive contains `nginx/certs/cf-origin.key`, the off-VM AES-256 rclone crypt escrow can restore/decrypt the secure remote, and the 2026-10-02 scheduled job completed with `Result=success` / `ExecMainStatus=0` and no failure marker. Existing database daily/monthly retention, uploads current/history semantics, business-context ownership, public API, Prisma/schema/migration, provider/payment/Accounting authority, direct-import allowance, scanner baseline, SCC and package dependencies remain unchanged. Detailed runbooks: `docs/runbooks/backup-recovery.md`, `docs/runbooks/backup-recovery.zh-CN.md`.

2026-10-02 post-modularization Accounting **Funds / explicit money-account selection** is **PR #2647 / CI #6749 GREEN / MERGE PENDING / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. Accounting adds a first-class `/accounting/funds` workspace and authenticated `GET/POST /accounting/account-transfers` capability. Transfers are Journal-native `TRANSFER / MANUAL / accounting.account_transfer.v1` facts written through the existing Journal authority with CAD BANK/CASH ASSET validation, UUID idempotency, period locks and normal Journal audit; no transfer table or Prisma change is introduced. `ACTUAL_TRANSFER` and note-required `ACCOUNT_ATTRIBUTION_CORRECTION` are distinguished without rewriting provider payout, Payroll or bank-evidence facts. A money-account prefill audit removes first-bank defaults from Inbox bank CSV, Provider Payout, reviewed payout CSV, Clover fee withdrawal, Payroll employee payment and CRA remittance; Expense funding was already unassigned-by-default. This remains entirely inside the existing Accounting/Web ownership and creates no context direction, direct-import allowance, scanner ceiling, SCC or `tools/architecture/context-baseline.json` change. Detailed record: `docs/archive/architecture/phase-9-accounting-reporting-analytics.md` §18.67.

2026-10-02 post-modularization Accounting **Expense source-evidence readiness / notification-to-bill linkage** shipped through **PR #2649 / CI #6758 GREEN / squash merge `b94faa98`**; additive migration `20261002154500_accounting_expense_evidence_link` is applied in production. Accounting Inbox separates expense-related classification from source-evidence sufficiency: notification-only or otherwise insufficient email bodies stay in the Pending Inbox with **Confirm & review** disabled until a retained formal source document is linked. New Accounting-owned `AccountingExpenseEvidenceLink` persists exactly one notification-Inbox -> source-Inbox relationship; linked source evidence is nested under the notification card and protected from independent reclassification/confirmation/discard/permanent deletion, with an explicit replacement workflow. Once evidence is ready, `POST /accounting/inbox/:inboxItemStableId/expense/review` atomically materializes the effective source as `AccountingExpenseDocument(PENDING_REVIEW)`, marks the source Inbox item `CONFIRMED`, closes a notification email as reviewed `OTHER_DOCUMENT`, and therefore removes the item from Pending immediately. The nullable Pending Inbox query regression is **MERGED / CI #6803 GREEN / PR #2663 / squash `a936d0e8`**. Follow-up Gmail message-level aggregation is **LOCAL IMPLEMENTED / USER REVIEW PENDING / CI NOT RUN / NO PRISMA / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE** on `feat/accounting-gmail-message-grouping`: ordinary body + attachment artifacts sharing one Gmail `gmailMessageId` are presented/count as one Inbox work item while their immutable SourceArtifacts remain separate; one uniquely eligible attachment becomes the preferred Expense source and same-message ordinary siblings close as supporting evidence when review starts. Ambiguous multi-attachment and Provider Financial/provider-recognized messages remain separate/fail closed. `AccountingExpenseEvidenceLink` remains reserved for later manual supplemental evidence. Final booking, Gmail acquisition ownership, Provider Financial authority, Expense Journal mapping and EFA semantics remain unchanged. Detailed record: `docs/architecture/accounting-document-recognition-human-review-plan.md`.

2026-09-30 post-modularization **Catalog Store Menu Slice 2A Store-aware contracts/consumers + Homepage follow-up** is **PRODUCTION VERIFIED / PR #2608 + #2610 / NO GRAPH OR BASELINE CHANGE**. Catalog remains menu owner; Brand/Store remains Store identity/config owner; Orders/POS, Offers and Uber consume Store-scoped Catalog contracts rather than persistence. Admin menu/options routes require selected Store context, Public Menu resolves the trusted configured Store, POS pricing keeps authenticated Store through Orders materialization, Daily Special Catalog subjects/timezone are Store-scoped, Uber Catalog source/reference/availability paths carry the target SanQ Store, and Homepage Featured candidate/ranking reads are Store-scoped. Production verification confirms all 7 Category and 23 Option Group Template roots are valid/non-null under `4750_Yonge_Street`, persisted-menu parity matches the pre-cutover baseline, and production has zero null-`Order.storeId` rows. Slice 2B source merged through PR #2616 / `51f3749a` / CI #6645. User-generated migration `20260930162009_post_mod_catalog_store_menu_not_null_contraction` was reviewed on `dev@88dd319a`, passed CI #6647 including committed-migration replay, and is now applied in production. Both root columns are physically NOT NULL; 7 Category and 23 Option Group Template roots remain under `4750_Yonge_Street`, with zero cross-Store bindings/components and clean post-deploy runtime logs. No context direction, dependency, provider protocol, scanner baseline or SCC changes were introduced; `catalog.store-menu-ownership.v1` is retired. Slice 3A merged through PR #2619 / CI #6655 / `e92ab60c` without a graph change. Slice 3B merged through PR #2620 / CI #6658 / `c08f02c6`: Catalog Admin exposes Store-scoped Item and brand-level Packaging reads, Item consumes Category/Item/Option/Packaging narrow contracts, and Options builds target-item choices from Category + Item reads rather than the combined snapshot. Slice 4 merged through PR #2621 / CI #6663 / `94fc6564` on those same directions: Marketing uses selected Store context only for Catalog targets/Daily Specials, Homepage exposes its own Featured candidate list, POS derives Store from the authenticated device, and the legacy combined `/admin/menu` + `/admin/menu/full` composition is removed. POS Orders preserves active Daily Special effective pricing through a narrow Catalog+Offers projection. Production now runs `main@94fc6564`; API/Web/Uber worker are healthy with clean post-deploy error scans, deployed source has no legacy full route/runtime consumer, Catalog roots remain 7 Categories / 23 Option Group Templates / 33 Items with zero NULL/foreign Store owners, both ownership columns remain NOT NULL and cross-Store option bindings/fixed components remain 0/0. Catalog Store Menu is **PRODUCTION VERIFIED / CLOSED**. No new context edge, direct-import allowance, scanner baseline or SCC was introduced.

2026-09-29 post-modularization **Catalog Store Menu Slice 1 ownership foundation** is **MERGED / CI GREEN / COMPANION MIGRATION MERGED / PR #2607 / MERGE `78f4e6d8` / FINAL HEAD `c69ce30b` / CI #6613 / NO GRAPH OR BASELINE CHANGE**. Catalog remains the owner; Prisma adds nullable `storeStableId` ownership only to MenuCategory and MenuOptionGroupTemplate, both referencing canonical `Store.storeStableId`, while MenuItem and MenuOptionTemplateChoice inherit Store ownership and MenuPackagingType remains a brand-level dictionary. User-generated migration `20260929235417_post_mod_catalog_store_menu_ownership_foundation` backfills the deterministic current Store `4750_Yonge_Street` before FK enforcement while intentionally retaining nullable compatibility fields. No TypeScript direct-import edge, public capability direction, architecture allowance, scanner ceiling or public SCC changes; `tools/architecture/context-baseline.json` remains unchanged. Detailed plan: `docs/archive/architecture/postmod-catalog-store-menu.md`.

2026-09-29 post-modularization Accounting **Gmail incremental intake + duplicate file-artifact contraction** is **PRODUCTION VERIFIED / FOLLOW-UP PR #2605 / MERGE `bfbf8e2c` / CI #6605 GREEN / MIGRATION `20260929214605_accounting_gmail_history_cursor` APPLIED / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. PR #2603 initially exposed that storage-less duplicate PDF rows violate `AccountingSourceArtifact_storage_check`; the merged follow-up keeps that invariant intact: byte-identical MANUAL_UPLOAD/EMAIL files create no second file SourceArtifact/InboxItem, delete the transient binary, and retain the duplicate event in Accounting audit metadata, while safe historical Gmail duplicate artifacts are audited and fully purged and protected/canonical evidence remains. Gmail polling persists additive nullable `AccountingAutomationConfig.gmailHistoryId`; first run bootstraps from the accounting start boundary, later runs consume Gmail history changes for `SanQ-Bills`, failures do not advance the cursor, and an expired cursor falls back to bounded bootstrap. Production migration evidence records the cursor column applied at `2026-09-29T23:35:17.182925Z`; live config carries cursor `562515`, audit contains 7 duplicate-skip plus 25 duplicate-purge events, and post-follow-up API logs contain zero `AccountingSourceArtifact_storage_check` matches. No public HTTP route, context direction, direct-import allowance, scanner ceiling, SCC, Journal/Expense authority, provider parser or Gmail trust-policy change is introduced.

2026-09-27 post-modularization Accounting **supporting/control-evidence Inbox + file-manager UX** is **MERGED / CI GREEN / PR #2575 / MERGE `10772af5` / FINAL HEAD `5a6f8eb7` / CI #6512 / WEB-ONLY / NO GRAPH OR BASELINE CHANGE**. It consumes the existing Accounting provider-financial contracts without adding a route or context edge: non-`STATEMENT` provider documents remain reconciliation/supporting evidence, while `STATEMENT` retains the existing settlement work queue. Inbox and the supporting archive expose key validated amounts and no-further-action guidance; Evidence File Manager reuses the existing protected artifact preview path per row. No public context direction, direct-import allowance, scanner baseline, SCC, Prisma/schema/migration, dependency, parser, Journal, settlement authority, provider runtime or file-move contract changes.

2026-09-25 post-modularization **A1 Unified Staff Entry + surface authorization** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2530 / squash `524588b6`; final CI #6361 passed Architecture and all API/Web gates. Identity remains the authentication owner and POS remains the device-credential owner; A1 adds only a bounded Staff OAuth audience inside Auth plus Web routing/presentation policy. Admin shell admission becomes ADMIN-only, Accounting remains ADMIN/ACCOUNTANT and POS remains ADMIN/STAFF. Existing STAFF-authorized Admin API capabilities used by POS are intentionally unchanged. No public context direction, direct-import allowance or SCC changes.

2026-09-25 post-modularization **A2 Accounting PWA direct-launch correction** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2531 / squash `7b096909`; CI #6363 passed all required jobs. The change is Web/PWA routing only: new Accounting installs launch `/accounting/dashboard`, while the localized `/accounting` root exists as a redirect for stale/cached PWA launch URLs. A1 middleware/layout/session and role authority remain unchanged; no context edge, scanner allowance, public contract owner, SCC, schema or provider/payment behavior changes.

2026-09-25 post-modularization **A3-A Printer-agent package / CI foundation** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2532 / squash `947df607`; CI #6365 passed Web/API plus the new printer-agent npm job. The existing Store Operations / POS / Print owner remains unchanged. `tools/printer-server` is now a repository-managed independent npm package using the production dependency set and npm lockfile, with the deployed BAT/VBS startup wrappers captured. Root pnpm workspace/lockfile and runtime PRINT_JOB/ACK, enrollment, dedupe and print-rendering behavior remain unchanged.

2026-09-25 post-modularization **A3-B Printer-agent deterministic rendering coverage** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2533 / squash `feb2f839`; CI #6367 passed Web/API plus printer-agent rendering tests. This remains an internal testability change inside the same Store Operations / POS / Print owner: receipt/kitchen rendering gains injectable test time while runtime defaults stay current time, label JSON construction is a pure function used by the unchanged Windows adapter, and module import is side-effect free while direct execution still starts the health server and cloud socket. No context edge, scanner allowance, SCC, schema, provider/payment or wire-contract change.

2026-09-25 post-modularization **A3-C Printer-agent transport / ACK / dedupe hardening** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2534 / squash `eb64a7a9`; CI #6370 passed Web/API plus printer-agent transport tests. The existing Socket.IO wire protocol and Print gateway ownership remain unchanged. The printer-agent PRINT_JOB callback is injectable for tests; completed-state persistence accepts an injected file path while production defaults remain the same; reconnect still rejoins the configured store on each connect. No new context edge, scanner allowance, SCC, schema or server retry-policy change.

2026-09-25 post-modularization **A4-A POS PWA identity / launch contract** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2537 / squash `6f77d5cc`; CI #6381 passed Web/API/printer-agent. This is Web/PWA presentation only: POS gains independent PWA identity `/pwa/pos`, language-neutral launch `/store/pos`, and POS-route metadata binding. Existing locale middleware, A1 Staff authentication/role routing, POS device-cookie gate, customer-display synchronization and printer-agent ownership are unchanged.

2026-09-25 post-modularization **A4-B Customer Display launch contract** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2538 / squash `2d0d1a58`; CI #6383 passed Web/API/printer-agent. The existing Store Operations display projection remains read-only and browser-local; route-specific metadata prevents it from inheriting the Customer PWA install identity and regression coverage locks the existing local sync behavior.

2026-09-25 post-modularization **A4-C1 Windows workstation launcher foundation** is **MERGED / CI GREEN / EXPLICITLY AUTHORIZED NEW OPERATIONAL BOUNDARY / NO GRAPH OR BASELINE CHANGE** through PR #2543 / squash `06afc5b5`; CI #6397 passed Web/API/printer-agent plus `windows-workstation`. The bounded `tools/windows-pos-workstation` owner coordinates the existing POS PWA, read-only Customer Display and printer agent without taking ownership of auth/device/business/sync/print semantics.

2026-09-28 post-modularization **A4 Windows POS workstation** is **SOURCE/CUTOVER COMPLETE / A4-D STORE INSTALLATION VERIFIED / ALL SOURCE PRS MERGED + CI GREEN / SAME AUTHORIZED OPERATIONAL BOUNDARY / NO GRAPH OR BASELINE CHANGE**. PR #2577 / squash `6fbac600` / CI #6518 replaced the ineffective Win32 style rewrite with targeted Chromium-native F11 fullscreen. PR #2578 merged as `29d1ab2c`; merged-head CI #6522 passed API/Web/printer-agent/windows-workstation after fixing PowerShell 5.1 implicit `ConfigPath` resolution for launcher/supervisor/installer. Existing store evidence covers logon startup plus repeated POS/Display recovery, and the operator has now completed the corrected real-store installation. A4 hands off to A5-A; future network/session/device/PWA-cache/printer resilience observations remain operational evidence rather than architecture debt. No context edge, scanner allowance, SCC, schema, dependency, provider/payment, auth/device, display-sync, recovery or print-contract change.

2026-09-28 post-modularization **A5 Critical Browser E2E** is **CLOSED / A5-A AUDIT COMPLETE / A5-B1 MERGED + CI GREEN (#2580 / `e7477ef2` / CI #6529) / A5-B2-A MERGED + CI GREEN (#2581 / `0627931b` / CI #6533) / A5-B2-B MERGED + CI GREEN (#2582 / `c8775b1c` / CI #6535) / A5-C1 MERGED + CI GREEN (#2583 / `8226f627` / CI #6539) / A5-C2 MERGED + CI GREEN (#2584 / `f5133dde` / CI #6543) / A5-D1 MERGED + CI GREEN (#2585 / `b3552526` / CI #6545) / A5-D2 MERGED + CI GREEN (#2586 / `89acbcde` / CI #6548) / A5-D3 MERGED + CI GREEN (#2587 / `82d10dc1` / CI #6552) / NO GRAPH OR BASELINE CHANGE**. The boundary remains test/CI-only: Playwright Chromium exercises the existing Web BFF, real API process and a disposable PostgreSQL 15 database populated by fail-closed fixtures. B2-A now proves ADMIN/ACCOUNTANT canonical identity/routing, Accounting root canonicalization, STAFF POS fail-closed behavior before device credentials, and logout/server-session revocation. B2-B extends only the disposable fixture/CI observation surface and is now merged/green; the protected Loyalty policy PATCH is blocked before MFA and admitted after the real email challenge. C1 is merged/green and adds only deterministic Customer/Loyalty/Coupon fixtures plus disposable membership-login challenge data hashed with the CI-only OTP secret. C2 is merged/green and proves the existing Cart -> Orders pricing -> Benefits -> zero-external Web payment-session path with an isolated disposable Customer; the paid Order is created through the internal STORE_BALANCE branch without entering a wallet or real Clover provider path. D1 is merged/green and proves the existing POS device owner from one-time enrollment through STAFF admission and authenticated store identity. D2 is merged/green and proves the existing guarded POS board/advance/print-status contracts across Orders-owned durable acceptance and Print-owned AUTO job persistence; CI #6547 only exposed an observable mid-dispatch state and CI #6548 passed after the test waited for both offline targets to settle. D3 is merged/green and adds one isolated disposable POS device plus browser assertions across existing language-neutral POS launch, POS manifest identity, local POS display snapshot projection, same-context read-only Customer Display and reload/session/device continuity. CI #6550 calibrated the loopback canonical origin; CI #6551 proved the production-style Turbopack browser job currently has no observable ready service-worker registration, so D3 deliberately does not claim or alter that runtime. D3 does not add a Customer Display server contract or claim Windows/offline-cache recovery semantics beyond what Chromium can actually observe. No production auth route, guard bypass, provider call, context edge, SCC, Prisma/schema/migration or ownership change is introduced. Detailed audit: `docs/archive/architecture/postmod-a5-browser-e2e.md`.

2026-09-28 post-A5 **PWA service-worker production-build compatibility** is **OPTION C MERGED + CI GREEN / MANIFEST + STANDALONE ONLY / PR #2589 / `bd884cc9` / CI #6556 / next-pwa DEPENDENCY CLEANUP MERGED + CI GREEN / PR #2590 / `bf85c79f` / CI #6558 / NO GRAPH OR BASELINE CHANGE**. The readiness audit confirmed that `next-pwa@5.6.0` depended on a Webpack hook while SanQ's canonical production/Browser E2E build is Turbopack, so the checked-in `public/sw.js` was only an inactive placeholder and CI #6551's missing ready registration was the expected build outcome. Option C formalized that observed product behavior instead of switching production bundlers or adding a new worker runtime: Customer/Admin/Accounting/POS retain manifest identity + standalone launch; Customer Display remains non-installable; no offline shell, API/data cache, background sync or offline order/payment/POS semantics are introduced. PR #2589 removed the inactive wrapper/placeholder and locked zero registration; PR #2590 removed the unused dependency/lockfile entries with pinned pnpm 9.0.0. Current manifests/lockfile contain no `next-pwa` reference. No Web Clover source, provider behavior, schema/migration, context edge, scanner allowance or SCC changes.

2026-09-28 post-modularization **Post-A5 Runtime Readiness R1** is **MERGED / CI GREEN / API CONTRACT ONLY / PR #2592 / `c6b14c34` / CI #6565 / NO MIGRATION / NO DEPENDENCY / NO PROVIDER CUTOVER**. Runtime/Data/CI/Ops owns explicit API probes: `/live` is dependency-free process liveness; `/ready` requires a non-recovery PostgreSQL query plus readable/writable `UPLOAD_ROOT`; existing `/health` remains the compatibility readiness alias for current CI/A5 consumers. External Clover/Uber/messaging/AWS/Google/Gmail reachability is intentionally excluded from whole-API readiness, and migration execution remains a deploy gate rather than an HTTP side effect. The only architecture-registry change classifies `apps/api/src/runtime` inside the already-existing `runtime-data-ci-ops` context; no new context, cross-context direction, direct-import allowance/count or SCC was introduced.

2026-09-28 post-modularization **Post-A5 Runtime Readiness R2** is **MERGED / CI GREEN / UBER WORKER HEALTH SEMANTICS ONLY / PR #2593 / `85d8d492` / CI #6569 / NO MIGRATION / NO DEPENDENCY / NO PROVIDER CUTOVER**. The dedicated Uber worker separates process liveness, local runtime readiness and operational degradation: `/live` performs no dependency work; `/ready` requires the existing PostgreSQL runtime to answer outside recovery plus both durable schedulers to have started and remain within heartbeat/stuck thresholds; `/health` reports `starting | ok | degraded | unhealthy` and returns healthy HTTP for degraded provider/poll/backlog telemetry while local runtime readiness remains `ok`. Workers still do not import Prisma/persistence: the application runtime-readiness port is implemented and wired by the already-existing Uber webhook persistence adapter, so no new cross-context direction/direct-import source was introduced.

2026-09-28 post-modularization **Post-A5 Runtime Readiness R3** is **MERGED / CI GREEN / DOCKER-COMPOSE HEALTH + STARTUP GATING ONLY / PR #2594 / `5cd67edf` / CI #6572 / NO MIGRATION / NO DEPENDENCY / NO PROVIDER CUTOVER**. Compose gives PostgreSQL a local `pg_isready` healthcheck, API a Node-20-local request to canonical `/api/v1/ready`, and the Uber worker a Node-20-local request to canonical `/ready`; API and worker use `depends_on.db.condition=service_healthy` so their initial startup waits for PostgreSQL acceptance. Web kept `service_started` coupling to API because Web-local health belonged to R4. No Dockerfile package/tool addition, nginx, provider/payment or bounded-context graph change was introduced.

2026-09-29 post-modularization **Post-A5 Runtime Readiness R4** is **MERGED / CI GREEN / CI + DEPLOY VERIFICATION ALIGNMENT / PR #2595 / `c05f8de7` / CI #6574 / NO MIGRATION / NO DEPENDENCY / NO PROVIDER CUTOVER**. Web owns a local `GET /health` route that returns only coarse Web process health, uses no BFF/API/provider dependency, and is exempt from locale middleware. Compose healthchecks Web against that local route while keeping API ordering at `service_started`, so Web readiness is not coupled to API readiness. Browser E2E startup waits directly on API `/api/v1/ready`, then on Web `/health`, then performs a separate Web BFF -> API readiness smoke before Playwright. The read-only `ops/verify-runtime-readiness.sh` follows the existing single-VM Compose model: it reports Compose state, runs `prisma migrate status`, verifies local API/worker/Web endpoints, then checks public Web health, public BFF -> API readiness and public menu. It never executes a migration and does not alter nginx/provider/payment behavior or application ownership.

2026-09-29 post-modularization **Post-A5 Runtime Readiness R5** is **PRODUCTION VERIFIED / CLOSED / ACTIVE RESTART + DEPENDENCY RECOVERY + DEGRADED READINESS + PUBLIC EDGE + FINAL HELPER-EQUIVALENT VERIFIED / NO SOURCE RUNTIME CHANGE**. Production runs clean `main@c05f8de7`. Active verification passed API-only restart, Uber-worker-only restart, Web-only restart and PostgreSQL stop/start recovery without unintended sibling restarts or restart loops. DB outage correctly forced API and worker readiness to HTTP 503 while their processes remained up, and both recovered automatically after PostgreSQL returned. Worker operational health also proved the degradation split: 3 pre-existing durable `orderAction` failures yielded `health=degraded` while `readiness=ok`. Final verification then confirmed all four Compose services `healthy`, Prisma `191 migrations found` + `Database schema is up to date!`, healthy local API/worker/Web contracts, and HTTP 200 for public Web health, public BFF readiness, and public menu. R5 is therefore fully closed. Detailed evidence remains in `docs/runbooks/runtime-readiness-production-verification.md`.

2026-09-29 post-modularization **7.2 Admin Members CUSTOMER target boundary contraction** is **CLOSED / MERGED + CI GREEN / PR #2598 / MERGE `265c9d88` / FINAL HEAD `d8f56419` / CI #6584 / NO MIGRATION / NO DEPENDENCY / NO GRAPH OR BASELINE CHANGE**. The existing `identity-customer-benefits` owner now treats CUSTOMER as an explicit member identity across authenticated Membership transport, Customer existence/order-context/admin contracts, Loyalty stable-ID resolution and payment Coupon reservation. The Admin Members adapter scopes list/target operations to CUSTOMER while preserving ADMIN/STAFF as authorized operators; Staff role/status administration remains under the existing Identity `/admin/staff` boundary. Orders continues consuming the same Membership public ports and gains stricter semantics without a new public direction. Closeout audit found no remaining production path that treats STAFF/ADMIN/ACCOUNTANT as member targets; remaining non-CUSTOMER role references in this scope are fail-closed regression assertions or the intentional STAFF operator contract. No direct-import allowance/count, context edge, SCC, Prisma/schema/migration, dependency, provider/payment or scanner-baseline change is introduced; the existing Customer-existence owner assertion is only synchronized to require role-aware CUSTOMER semantics.

2026-09-28 post-modularization **SanQ MCP behavior tests** are **CLOSED / MERGED + CI GREEN / PR #2588 / MERGE `d11088c6` / CI #6554 / ACTIVE CI SAFETY GATE / TEST-ONLY TOOLING HARDENING / NO GRAPH OR BASELINE CHANGE**. The merged slice leaves `ops/sanq-mcp/server.py` behavior unchanged, loads it under a stdlib-only test harness, and locks production/workspace separation, sensitive-path rejection, process allowlists, Git/PR write guards, read-only SQL policy, secret redaction and bounded output. API CI continuously runs the standard-library `unittest` gate after the existing Python compile check; no Python dependency, application context edge, runtime tool permission or deployment behavior changes were introduced.

2026-09-26 Accounting **Clover pre-sync financial authority Slice A + zero-activity batch-gap correction** is **PRODUCTION VERIFIED / CLOSED / PR #2547 + PR #2549 / CI #6419 GREEN / PRODUCTION `main@b7a01075` / READ-ONLY SHADOW / NO GRAPH OR BASELINE CHANGE**. Production ingestion materialized 113 unique Clover `BATCH_CONTROL` documents through 2026-09-25, all parser v9 `SUCCESS`, with zero conflicting Batch IDs. June closes uniquely over 27 actual provider batches to 336,210c / 180 sales / 9,896c Tips / 0 refunds; July closes uniquely over 31 batches to 350,132c / 230 sales / 7,207c Tips / 0 refunds with explicit surcharge 5,551c. The authenticated production shadow route returned HTTP 200 and produced zero Journal entries. The work remains inside the existing Accounting L3 owner and Accounting -> Orders diagnostic-only public direction; no direct foreign-owner import, context direction, scanner allowance, SCC, Prisma/schema/migration, dependency, Journal mutation or payment/provider runtime cutover was introduced.

2026-09-26 Accounting **Clover payment-fact cutover Slice B** is **SOURCE + USER-GENERATED ADDITIVE MIGRATION MERGED TO DEV / CI GREEN / CUTOVER NOT SET / NO GRAPH OR BASELINE CHANGE**. The source merged through PR #2552 / squash `a8b89dae`; user-generated migration `20260926064114_accounting_clover_payment_fact_cutover_contract` is on `dev@459034c2` and was reviewed as a single nullable `TIMESTAMP(3)` column with no default, backfill, DROP, constraint tightening or data rewrite. CI #6431/#6432 are green. Architecture remains unchanged: Accounting owns the one-way durable cutover fact, the POS runtime flag is not Accounting authority, the cutover writer still has zero production callers, and no actual production timestamp has been recorded. Slice E provider-tip completeness remains a hard cutover gate.

2026-09-26 Accounting **Clover historical authority replacement Slice C** is **MERGED / CI GREEN / READ-ONLY / NO SCHEMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE** through PR #2554 / squash `00472a34`; CI #6439 passed. The existing Accounting L3 owner reuses Slice A's closed Clover Closeout/Statement projection, reads historical Accounting Journals and existing Pending reconciliation, and exposes a GET-only deterministic preview with plan hash. It adds no cross-context import, package dependency, scanner allowance, SCC, persistence model or Journal write path. Production read-only evidence fixes the Accounting-start boundary: the excluded 2026-06-01 bank deposit 47,922c equals 2026-05-29/30/31 pre-start Closeouts exactly. June's in-scope Pending delta is +12,863c but remains blocked because surcharge is UNKNOWN; July has sufficient provider evidence for a balanced +31,325c Pending / -18,567c Store Cash / +7,207c Tips / +5,551c surcharge draft. Slice D posting remains blocked.

2026-09-26 Payments/Accounting **Clover post-cutover fact completeness Slice E1** is **SOURCE + USER-GENERATED ADDITIVE MIGRATION ON DEV / CI #6448 GREEN / NO CUTOVER / NO GRAPH OR BASELINE CHANGE**. Source merged through PR #2556 / squash `ae6420fc`; migration `20260926132951_add_payment_transaction_tip_cents` is on `dev@656265d0` and adds one nullable `INTEGER` only. E1 stays within the existing Payments owner and existing Accounting -> Payments public read direction: `PaymentTransaction.tipCents`, `PaymentFinancialFactV1.tipCents`, Platform v3 provider `tipAmount`, base + tip + additional-charges customer total, and strict POS canonical success. Production Web Ecommerce remains unchanged.

2026-09-26 Payments/Orchestration/Accounting **Clover reversal fact completeness Slice E2** is **MERGED TO DEV / CI #6449 GREEN / NO NEW SCHEMA / NO MIGRATION / NO CUTOVER / NO GRAPH OR BASELINE CHANGE** through PR #2557 / head `7bf25b71` / squash `8bb86e42`. The existing POS payment composition layer separates expected refunded tip from additional charges using immutable E1 sale facts; Payments reads and persists provider-proven refund/void tip and publishes nullable `PaymentReversalFinancialFactV1.tipRefundCents`; Accounting only exposes the field in its existing read-only canonical-change preview. Webhook-only reversal evidence remains nullable/fail-closed. This uses the already-existing Orchestration -> Payments and Accounting -> Payments directions and introduces no context direction, scanner allowance, SCC, package dependency, ownership transfer or Accounting writer.

2026-09-27 Accounting/Payments **Clover durable cutover scope Slice E3** is **MERGED / CI #6481 GREEN / OPTION A PROVIDER-WIDE CUTOVER RETAINED / TIMESTAMP UNSET / NO GRAPH OR BASELINE CHANGE** through PR #2566 / squash `e7e80f75`. The persisted `providerPaymentFactCutoverAt` remains provider+store scoped. POS may go live operationally first, but Accounting keeps provider-document authority until production Web Clover also migrates to Unified Payments canonical facts. The cutover writer requires explicit POS Terminal + Web Ecommerce canonical-fact acceptance timestamps at/before the requested provider-wide cutover, records that evidence in the Accounting audit log, and the architecture gate scans the full API source tree while still requiring zero production callers. No source-scoped persistence mechanism, route, feature-flag listener or new context edge is introduced. The next gate is external POS Terminal real-device acceptance/operational go-live; no Accounting E4 source change is scheduled before that evidence.

2026-09-26 Accounting **Clover historical authority replacement Slice D** is **PRODUCTION VERIFIED / CLOSED / NO SCHEMA / NO MIGRATION / NO GRAPH OR BASELINE CHANGE**. Source merged through PR #2558, with the Statement grouped-header parser v11 hotfix merged through PR #2562 / squash `24807180`. June Sales Report controls exactly match the selected post-start Closeouts and provide 4,918c explicit surcharge, yielding +12,863c Clover Pending / +398c Store Cash debit / +8,343c Tips / +4,918c surcharge; July uses provider-proven +31,325c Pending / -18,567c Store Cash / +7,207c Tips / +5,551c surcharge. Production fresh preview was verified, then exactly two compensating authority-adjustment Journals were posted and a fresh preview returned `0 READY / 2 POSTED / 0 BLOCKED` / `ALREADY_POSTED`. Existing historical Journals were not rewritten, production Web Clover behavior is unchanged, and `providerPaymentFactCutoverAt` remains unset.

2026-09-25 post-modularization **P0 reproducibility + Orders hygiene** is **MERGED / CI GREEN / NO GRAPH OR BASELINE CHANGE** through PR #2529 / squash `dfb93962`; CI #6358 passed Architecture and all API/Web gates. Both Docker builders now pin `pnpm@9.0.0`, matching the root `packageManager` and CI without changing manifests/lockfiles. The verified no-op `NotificationProcessor` and its same-context `OrdersModule` provider registration are deleted; it had no event consumer, scheduler or public contract. Neither change adds/removes a cross-context edge, scanner allowance or public SCC, and no runtime business/payment/provider semantics are changed.

2026-09-21 post-modularization Accounting Expense payment-completion + records UX is **MERGED / CI GREEN / NO MIGRATION / NO NEW DEPENDENCY** through PR #2446 / final head `9439dd7b` / squash `502647b8`; final PR CI #6078 passed Architecture and all required API/Web checks. It stays wholly inside the existing Accounting L3 owner plus its Web adapter: confirmed Expenses with an empty payment-allocation set gain a one-way, audited completion route; already-completed or already-posted facts cannot be replaced in place. The Expenses page queries the full confirmed-Expense set with composable date/minimum-amount/payment filters before offset pagination and reuses the existing evidence boundary. No context direction, direct-import allowance, scanner baseline, public SCC, Prisma schema, Journal authority or Phase 9 status changes.

2026-09-21 Post-Modularization Accounting **B1-A Expense split ownership foundation** is **PRODUCTION DEPLOYED / MIGRATION VERIFIED / NO GRAPH CHANGE**. Source merged in PR #2448 as `8614633a`; user-generated migration `20260921224139_post_mod_accounting_b1a_expense_split_ownership` is applied in production and `AccountingExpenseSplit` exists.

2026-09-21 Post-Modularization Accounting **B1-B Expense owner-read + atomic Journal authority** is **PRODUCTION VERIFIED / CI GREEN / NO GRAPH CHANGE / NO REPORT CUTOVER** through PR #2449 / squash `324a16eb`; final head `acb8db42` passed CI #6086. Real reviewed Expense `expense_iet91ut05fafso8rl48kds9v` confirms Expense-owned split/payment persistence and same-transaction canonical Expense v1 Journal authority in production.

2026-09-21 Post-Modularization Accounting **B1-C0 Expense report parity preview** is **PRODUCTION PARITY EVIDENCE PASSED / MERGED / CI GREEN / READ-ONLY / NO GRAPH CHANGE** through PR #2450 / squash `f164be7a`; final head `12909b5d` passed CI #6090. Full-range read-only reconstruction from accounting start 2026-06-01 has zero split or Journal-anchor blockers and exact Expense P&L/input-tax/payment-account/OPERATING-cashflow parity.

2026-09-21 Accounting **B1-C1 authoritative Expense report cutover** is **PRODUCTION VERIFIED / MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2452 / squash `cdd3b47a`; final head `dc849d20` passed CI #6099. Production runs `cdd3b47a`; post-cutover Expense `expense_bmwt1anetgvhiglbc6wsjzf8` creates ExpenseSplit + canonical Expense v1 Journal and zero legacy Transaction rows, proving the Journal-only cutover in production. Authoritative P&L/export, account-balance and cashflow read canonical Journals including `EXPENSE_DOCUMENT`.

2026-09-22 Accounting **B1-C2 Expense compatibility contraction** is **PRODUCTION VERIFIED / CLOSED / MIGRATION DEPLOYED / NO GRAPH CHANGE**. Source merged through PR #2456 / `1cd8ee92`; migration `20260922041449_post_mod_accounting_b1c2_drop_legacy_accounting_transaction` is committed at `24e99b40`, CI #6110/#6111 passed and production applied it at `2026-09-22T04:34:24Z`. Production confirms `AccountingTransaction` and `AccountingSourceType` are absent, the two legacy diagnostics are unregistered, and post-migration Expense `expense_v618ly4fflr6jzyvgeiz3e16` still produced one ExpenseSplit, one complete payment allocation and one balanced canonical Expense Journal. No context direction or scanner allowance changed. The Expense compatibility gate is closed and B2 Canonical Sales Analytics is unblocked for readiness audit.

2026-09-22 Accounting **B2-P0 Canonical SALE continuity hardening** is **P0A PRODUCTION VERIFIED / P0B PRODUCTION VERIFIED + COMPLETE / NO GRAPH CHANGE**. P0A caught up the post-2026-09-13 gap through the existing guarded replay and production read-only verification showed 131 immutable SALE facts / 131 exactly-one canonical SALE Journal anchors / zero missing / zero duplicate for the catch-up window. P0B merged through PR #2459 as `2c4cb834`; CI #6118 passed all Architecture/API/Web gates. Forward Web Order `c6ab16o6d7urm906lohrep6yg` proves automatic convergence: paid `2026-09-22T15:09:16.738Z`, immutable SALE fact at `15:09:16.846Z`, exactly one canonical SALE Journal at `15:09:27.551Z`, debit=credit=1495 cents, with processor log `RECENT scanned=23 / alreadyPosted=22 / posted=1 / blocked=0 / failed=0 / complete=true`. The processor remains inside the existing Accounting -> Orders and Accounting -> Brand/Store public directions and Uber remains statement-authoritative until `liveOrderFactCutoverAt`; no Orders -> Accounting edge, direct foreign-owner Prisma read, queue/table, schema/migration, package, scanner allowance or public SCC change was introduced.

2026-09-22 Accounting **B2-A Sales Analytics contracts + attribution policy** is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2461 / squash `1c1549c2`; final head `8f982260` passed CI #6125 after initial CI #6124 reported only formatting failures. Orders publishes `ORDER_SALES_ATTRIBUTION_READER` as a non-monetary public boundary for SALE/change descriptive attribution, while Accounting owns the Sales source/account/tender/coverage policy. The existing Accounting -> Orders public direction remains unchanged; no scanner allowance, SCC, schema/migration or route/UI authority change was introduced.

2026-09-22 Accounting **B2-B Canonical Journal Sales projection** is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2462 / squash `fe9b08da`; final head `645f0423` passed CI #6130. The Accounting-owned read-only `/accounting/report/sales` projection reads canonical Journal amounts through `ACCOUNTING_DB`, joins Orders only through `ORDER_SALES_ATTRIBUTION_READER`, and reads provider identity/coverage from Accounting-owned persistence/query services. Broken Accounting provider-document or Uber historical-reversal references fail closed; missing Orders descriptive attribution remains explicitly `UNATTRIBUTED`. No new context direction, direct foreign-owner Prisma read, scanner allowance, SCC, schema/migration, package or posting mutation was introduced.

2026-09-22 Accounting **B2-C Sales UI cutover** is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2463 / final head `b870ae1d` / squash `db7a7b65`; CI #6132 passed the required API/Web/Architecture gates. The Web Sales page consumes the existing canonical `/accounting/report/sales` contract and no longer reads P&L or `/accounting/report/slice` for its own display. This remained a Web consumer cutover only: no backend owner edge, schema/migration, package, scanner allowance, SCC or Journal mutation was added.

2026-09-22 Accounting **B2-D Dashboard Canonical Sales cutover** is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2464 / final head `3530764e` / squash `9e0dac17`; CI #6134 passed all required API/Web/Architecture gates. Dashboard keeps its existing Accounting-owned summary/expense/attention read path and replaces only the channel/payment sales overview with the already-established `AccountingSalesAnalyticsReport` from `/accounting/report/sales`. Channel and canonical primary-payment rows display Journal-owned `netSalesRevenueCents`; tender/provider/source/daily detail stays on the full Sales page. No API owner edge, schema/migration, package, scanner allowance, SCC, posting or settlement mutation was added.

2026-09-22 Accounting **B2-E Legacy Sales slice cleanup** is **MERGED / CI GREEN / PRODUCTION VERIFIED / NO GRAPH-COUNT CHANGE** through PR #2465 / final head `bff7899a` / squash `3448c271`; CI #6136 passed all required API/Web/Architecture gates. The zero-consumer `/accounting/report/slice` route, `AccountingOrderDimensionSlice`, `AccountingService.dimensionSlice()`, Accounting -> `OrderReportingFactsModule` composition dependency and paid-total-only `readPaidTotalDimensionsForRange()` contract/types are removed. The shared Orders reporting module remains required by `apps/api/src/reports/reports.module.ts`; B5-D later narrows that operational Reporting seam to Homepage `readItemsForRange()` plus B5 store-scoped operational facts and contracts the obsolete `readMetricsForRange()` path. The Accounting -> Orders context direction still exists independently through canonical financial facts and Sales attribution, so the repository graph count remains unchanged. Production deployment of `3448c271` showed Dashboard and canonical `/accounting/report/sales` returning 200, zero post-deploy `/accounting/report/slice` traffic, no Web runtime errors, and balanced read-only canonical Sales Journal populations; the operator reported no visible anomaly. **B2 Canonical Sales Analytics is therefore PRODUCTION VERIFIED / CLOSED.** No schema/migration, package, scanner allowance, SCC, posting or settlement mutation was introduced.

2026-09-22 Accounting **EFA-B1 Expense funding attribution foundation** is **MERGED / CI GREEN / MIGRATION REVIEWED + APPLIED TO PRODUCTION / NO GRAPH CHANGE** through PR #2468 / squash `2250b22d`; PR CI #6145 passed. User-generated migration `20260922183548_accounting_efa_b1_funding_attribution_foundation` was reviewed as additive-only, committed to `dev` as `3e445345`, and applied successfully in production at `2026-09-22 22:51:15Z`. The additive Accounting-owned schema seam introduces Expense funding versioning, nullable split -> funding-account attribution and an account-level Management-Expense inclusion policy while preserving historical Expense v1 allocations/Journals and the generic Journal schema.

2026-09-22 Accounting **EFA-B2 canonical Expense v2 posting** is **MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2469 / `6674ab1cdd6bcba78998698cde69469c40b0b03d`; CI #6150 passed. It adds `CanonicalExpenseFactV2`, persists source authority through split-level funding, groups one Expense into 1..N balanced Journals by funding account with deterministic account-scoped v2 idempotency, validates active CAD operational ASSET funding accounts, keeps v1 authority frozen, and reuses the existing caller-owned Serializable Expense transaction / Journal period-lock / idempotent-replay paths. No new context direction, direct-import allowance, scanner baseline, SCC, package, provider path or Prisma migration is introduced; the later EFA closeout is now production-verified and B3 may proceed to readiness audit.

2026-09-22 Accounting **EFA-C Expense write/UI cutover** is **MERGED / CI GREEN / PRODUCTION DEPLOYED / INCLUDED-ACCOUNT WRITE PATH VERIFIED / NO NEW MIGRATION / NO GRAPH CHANGE** through PR #2470 / final head `483109e6` / squash `42e25b04`; CI #6155 passed API/Web/Architecture gates. Current Expense and Inbox writes stay inside Accounting but move to explicit version-2 split funding; historical v1 allocation reads and completion remain available. The Web adapter moves payment-account selection onto each category row, adds split-level completion for confirmed-unposted v2 Expenses, and records/query dual-reads v1/v2 funding. Accounting Settings exposes create/view/update configuration for `includeFundedExpensesInManagementReports`. Production `expense_nha2w24tprp8s74921k3ge9p` persisted v2 split funding to `account_primary_bank`, proving the active cutover write path. There is no new context direction, direct-import allowance, scanner baseline, SCC, package/provider change, Prisma schema change or JournalLine funding dimension.

2026-09-22 Accounting **EFA-D Management reporting cutover** is **PRODUCTION VERIFIED / CLOSED / NO NEW MIGRATION / NO GRAPH CHANGE** through PR #2471 / final head `ddb01f74` / squash `2d3abc0e`; CI #6158 passed. Reporting remains inside the existing Accounting owner: Dashboard/P&L/category/trend and Management/Boss exports use an explicit Management projection scope that filters only Expense v2 Journal groups by the funding account's management-inclusion policy; raw transaction CSV stays canonical. Account balance/movement and actual cash flow keep their existing independent canonical Journal paths, while input-tax recognition is accumulated before the Management P&L filter. Production verification passed for included Primary Bank, excluded CIBC and mixed CIBC + Primary Bank v2 Expenses. The mixed document created exactly two balanced account-scoped Journals, the excluded CIBC group remained canonical while disappearing from Management Expense, both new verified v2 documents have zero legacy payment-allocation rows, and Management-vs-canonical arithmetic reconciles exactly. **EFA is closed and B3 is ready for readiness audit.** No new context direction, direct-import allowance, scanner baseline, SCC, package/provider path, Prisma schema/migration or JournalLine dimension is introduced.

2026-09-22 Accounting **B3-A canonical Trial Balance core** is **MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2475 / PR head `8a9280a5` / squash `9c92eeda`; PR CI #6171 and merged-head CI #6172 passed. Readiness inspection proves the Journal/CoA is sufficient and B3 remains an Accounting-owned read-model project. B3-A adds Accounting-local contract/policy/service/tests and an AccountingModule provider: it reads canonical Journal lines and account metadata, applies business-timezone/accounting-start range semantics, explicit `OPENING_BALANCE` treatment, account-class normal sides, per-currency whole-ledger scope and period-close metadata, while rejecting any imbalance. It deliberately does not consume P&L Management filtering, Orders/Payments/Loyalty/Uber facts, store filters or provider parser arithmetic. No new context direction, direct-import allowance, scanner baseline, public SCC, package dependency, Prisma schema/migration or posting behavior is introduced. Detailed readiness evidence: `docs/archive/architecture/accounting-b3-trial-balance-readiness.md`.

2026-09-22 Accounting **B3-B Trial Balance HTTP/public contract** is **MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2476 / final head `7b859b69` / squash `ec2cff0f`; PR CI #6175 and merged-head CI #6176 passed. The existing authenticated `AccountingReportsController` adds only `GET /accounting/report/trial-balance`, accepts `from?` / `to?` / `currency?`, returns the existing versioned `AccountingTrialBalanceReportV1`, and delegates unchanged query values to `AccountingTrialBalanceService.project`. CAD defaulting, date/clamp policy, Journal reads and all monetary projection remain exclusively in B3-A; transport characterization preserves B3-A BadRequest/Conflict semantics and guards against route-local Prisma, Management projection, ExpenseDocument or Orders arithmetic. No Web/PWA UI, export, Balance Movement, old account-balance contraction, schema/migration, store filter, FX conversion, posting change, new context direction, scanner allowance or SCC is introduced.

2026-09-23 Accounting **B3-C Balance Movement Statement** is **MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2478 / final head `12597b96` / squash `dcf12666`; final PR CI #6180 passed Architecture, API/Web lint/build/strict/test gates after the initial #6179 API-lint-only retry. The Accounting-local service depends only on `AccountingTrialBalanceService`, never on Prisma/Journal/Management reporting directly, and projects ASSET / LIABILITY / direct EQUITY account movement plus a `REVENUE - EXPENSE` recorded-earnings bridge from the versioned B3-A rows. Opening, period and closing equations each require `Assets - Liabilities - Direct Equity - Recorded Earnings = 0`; source Trial Balance balance, account roll-forward, currency and duplicate account IDs are revalidated fail-closed. The contract carries zero-management-opening versus explicit-opening-Journal basis metadata while keeping `absoluteBalanceClaim=false`, and the existing Reports controller adds only authenticated `GET /accounting/report/balance-movement`. No Web/PWA/export, old account-balance contraction, store filter, FX conversion, Prisma/schema/migration, posting change, new context direction, scanner allowance or SCC is introduced.

2026-09-23 Accounting **B3-D production reconciliation / closeout** is **PRODUCTION VERIFIED / B3 CLOSED / NO MIGRATION / NO GRAPH CHANGE**. Live authenticated Trial Balance and Balance Movement responses were reconciled against read-only canonical Journal/CoA data. Current production has 1,505 CAD Journals / 4,906 lines, debit=credit=`7,869,502c`, zero unbalanced entries, zero non-CAD entries/accounts and zero explicit `OPENING_BALANCE` entries. The July Trial Balance reconciles opening=`1,431,643c`, period=`2,510,683c`, closing=`3,562,773c` on both balance sides; Balance Movement opening/period/closing equations each reconcile to `0c`, accounting-start clamp and Toronto timezone semantics passed, and the CIBC Management-excluded Expense v2 funding facts remain present canonically at `-10,213c`. Ten Journals still have null `storeStableId`, including seven Expense v2 Journals, so v1 remains correctly `WHOLE_LEDGER` with no store filter. B4 is now the next Accounting reporting work package.

2026-09-23 Accounting **B4-A Statements Web UI cutover** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2482 / head `8cb87700` / squash `58aa54c0`; CI #6190 passed. This is a Web-adapter-only consumer change: `/accounting/reports` consumes the already-owned B3 Trial Balance / Balance Movement HTTP contracts through shared Accounting Web DTOs, separates Management P&L from canonical statements, and no longer consumes legacy `/accounting/report/account-balance`. The page exposes B3 effective range, WHOLE_LEDGER/currency/timezone, period-close and zero-opening semantics without recalculating financial amounts. Business-date presets now use America/Toronto date-only helpers. The legacy account-balance API remains registered for later contraction; no Accounting owner edge, direct foreign Prisma read, scanner allowance, public SCC, posting behavior or financial authority changes.

2026-09-23 Accounting **B4-B Statement exports** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2483 / head `c42ea444` / squash `cbd8bb1d`; PR CI #6195 passed. Four Accounting report export routes are transport/presentation adapters only. `AccountingStatementExportService` depends exclusively on the existing Accounting Trial Balance and Balance Movement services plus the Accounting audit writer/DB seam; renderers accept versioned B3 reports and never query Journal, Orders, Payments, External Channels or Management reporting. The Web adds only download links. The existing public context directions, direct-import baseline and SCC state are unchanged.

2026-09-24 Accounting **B4-C1 Statement -> Journal drill-through** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2503 / final head `fd27149e` / squash `43b05537`; CI #6268 passed. The read-only Accounting statement drill-through reuses B3 Trial Balance statement-scope resolution and queries only Accounting-owned account/Journal/category persistence. It returns the complete balanced Journal, highlights the selected account lines and preserves stable source-fact identity without importing or querying Orders, Payments, Payroll, Expenses, provider integrations or payout/settlement services. PAYOUT therefore appears through the same canonical `accounting.provider_payout.v1` lineage as any other Journal source instead of creating a provider-specific edge. No public context direction, direct-import baseline, scanner allowance or SCC changed.

2026-09-24 Accounting **B4-C2 Journal -> Source Fact navigation** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO JOURNAL CHANGE / NO GRAPH CHANGE** through PR #2504 / final head `358ef7cf` / squash `151cf0f0`; CI #6271 passed. The Reports Web adapter resolves only reliable `sourceFactType + sourceFactStableId` identities into existing UI routes; additive same-owner exact filters keep bounded Accounting lists navigable, while unmapped identities remain visible without links. No foreign-owner query/import, schema/package, route family, context direction, direct-import allowance, scanner allowance or SCC changed.

2026-09-24 Accounting **B4-D1 Management P&L adjustment decomposition** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO JOURNAL OR P&L ARITHMETIC CHANGE / NO GRAPH CHANGE** through PR #2505 / final head `336a541b` / squash `8928580f`; CI #6274 passed. Existing non-Provider-Statement ADJUSTMENT facts remain the monetary authority for `adjustmentCents`; the Accounting report projection additionally carries reconciled explanation-only adjustment effects. Web and Management exports are presentation consumers only, and Cash Movement remains unchanged because it was already Journal-only.

2026-09-24 Accounting **B4-D2 Sales equal-period coverage guard** is **MERGED / CI GREEN / ADDITIVE SALES V1 METADATA / NO MIGRATION / NO DEPENDENCY / NO JOURNAL OR SALES MONEY CHANGE / NO GRAPH CHANGE** through PR #2506 / final head `4c9c5f63` / squash `a72dd12b`; CI #6276 passed. `AccountingSalesAnalyticsService` exposes its already-owned canonical `accountingStartDate`, and the Sales Web adapter suppresses a prior-period request unless the entire equal-length range is inside Accounting coverage. No additional DB/owner query, P&L fallback, legacy Order reporting seam, context direction, direct-import/scanner allowance or SCC was introduced.

2026-09-24 Accounting **B4-D3 legacy account-balance HTTP contraction** is **PRODUCTION VERIFIED / MERGED / CI GREEN / HTTP CONTRACT CONTRACTION / NO MIGRATION / NO DEPENDENCY / NO JOURNAL OR REPORT ARITHMETIC CHANGE / NO GRAPH CHANGE** through PR #2507 / final head `82b43a52` / squash `286888cf`; CI #6278 passed. Production `main@286888cf` no longer maps `GET /accounting/report/account-balance`, and post-deploy Accounting runtime inspection found zero 4xx/5xx responses and zero API/Web ERROR lines while canonical Sales, P&L, Cash Movement, Trial Balance and Balance Movement served live 200 responses. This contraction changes no context ownership, direct-import edge, scanner allowance or SCC.

2026-09-24 Accounting **B4 Reporting polish** is **PRODUCTION VERIFIED / CLOSED / NO GRAPH CHANGE**. B4-A/B/C1/C2/D1/D2/D3 are complete; the deployed closeout introduces no new public dependency direction, direct-import allowance, scanner exception or SCC.

2026-09-24 **B5-B1 Admin Business Reports / Orders operational facts** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH-DIRECTION CHANGE** through PR #2511 / final head `35e76d0f` / squash `35ba5d52`; CI #6291 passed. The existing Orders-owned `ORDER_REPORTING_FACTS_READER` gained additive store-scoped, half-open-range operational Order/item facts while its legacy methods remained unchanged. No Reporting runtime consumer was added in B1. Orders still owns persistence reads and immutable component decoding, exports no customer PII/raw snapshot JSON, and does not read `PosPrintJob` or import POS internals.

2026-09-24 **B5-B2 Reporting -> Brand/Store operating-context composition seam** is **MERGED / CI GREEN / EXPLICITLY ARCHITECTURE-AUTHORIZED / READ-ONLY / NO MIGRATION / NO DEPENDENCY** through PR #2513 / final head `7a8b09eb` / squash `c64c07d3`; CI #6298 passed. `ReportsModule`, already listed in `compositionRootsExcluded`, imports only Brand/Store `public-api` modules/tokens and adapts `BRAND_STORE_CONFIG_READER`, `STORE_SCHEDULE_READER` and `STORE_STATUS_READER` into Reporting-owned `REPORTING_STORE_OPERATING_CONTEXT_QUERY`. This deliberate conceptual `accounting-reporting-analytics -> brand-store` read direction did not increase `legacyDirectImportLimits`, add a scanner exception or create a new SCC. Reporting business code/contracts do not import Store internals. The normalized contract carries stable store identity, timezone, active state, current configured business hours/holidays, effective current open/pause state and explicit `CURRENT_CONFIGURATION_ONLY` historical coverage.

2026-09-24 **B5-C1 Business Operations projection + anomaly engine** is **MERGED / CI GREEN / ADDITIVE HTTP CONTRACT / NO MIGRATION / NO NEW ARCHITECTURE DIRECTION** through PR #2514 / final head `d8f21ca6` / squash `af57715f`; CI #6303 passed. Reporting owns `REPORTING_BUSINESS_ORDER_FACTS_QUERY` and `BusinessOperationsReportService`; the already-registered `ReportsModule` composition root adapts B5-B1 Orders operational facts while the service itself depends only on Reporting-owned Orders and Store-context ports. The additive `GET /reports/business` route does not contract legacy `GET /reports`. No POS/Print import, Prisma import, direct-import allowance, scanner exception or SCC was added; print coverage remains explicitly `UNAVAILABLE` until a separately reviewed public seam exists.

2026-09-24 **B5-C2 Admin Today-first operating-monitoring UI** is **MERGED / CI GREEN / PRODUCTION DEPLOYED + OBSERVED / NO BACKEND DEPENDENCY / NO MIGRATION / NO PACKAGE CHANGE / NO GRAPH CHANGE** through PR #2515 / final head `6f455230` / squash `dfa8e21c`; CI #6306 passed. Production `main@81784c85` was redeployed and operator checks exercised Today / Yesterday / 7d / 28d / 90d; five `GET /api/v1/reports/business` requests returned HTTP 200, legacy root `GET /api/v1/reports` recorded zero requests, and Web logs had no ERROR. The Web/Admin adapter consumes the existing C1 contract and reuses the existing Admin Store selector in `operations` mode; no API context import, scanner allowance, composition root, public dependency direction or SCC was added.

2026-09-24 **B5-D legacy report contraction + confidence-display closeout** is **PRODUCTION VERIFIED / B5 CLOSED / HTTP CONTRACT CONTRACTION / NO MIGRATION / NO PACKAGE CHANGE / NO NEW GRAPH DIRECTION** through PR #2520 / final head `3371e8a4` / squash `7a6908ac`; final CI #6327 passed. The zero-consumer root `GET /reports`, its mixed-KPI `ReportsService.getReport()` projection and Orders/Reporting `readMetricsForRange()` DTO path are removed. Homepage weekly ranking intentionally keeps `REPORTING_TOP_ITEMS_QUERY`, `ReportsService.getTopItemsForRange()` and `readItemsForRange()`, so the existing Reporting -> Orders composition direction remains but narrows; no direct-import limit, scanner exception or SCC changes. Web centralizes `OPERATING_CONTEXT_PARTIAL` in Coverage while preserving `LOW_SAMPLE` card warnings. Production `main@7a6908ac` mapped only `GET /api/v1/reports/business`; Today / Yesterday / 7d / 28d / 90d all returned HTTP 200 for Store `4750_Yonge_Street`, Homepage featured returned 200, legacy root report traffic stayed at zero, Web logs had no ERROR, and the operator reported no visible UI anomaly. The only inspected API ERROR was an unrelated unauthenticated `/auth/me` 401. B5 is therefore **PRODUCTION VERIFIED / CLOSED**.

2026-09-23 Accounting **PAYOUT-A Provider payout / bank receipt foundation** is **MERGED / CI GREEN / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2484 / final head `7e094c8b` / squash `b919990f`; CI #6198 passed after initial #6197 reported only Prettier findings. The Accounting-local policy freezes `accounting.provider_payout.v1` independently from provider monthly statements and maps each provider to the same existing PLATFORM_WALLET pending asset already used by settlement posting. The payout draft is a canonical `TRANSFER` / `PAYMENT` Journal from provider pending to an active CAD BANK asset. Cash Movement admits TRANSFER Journals and still derives movement only from CASH/BANK lines, so internal CASH↔BANK transfers net to zero while PLATFORM_WALLET→BANK payouts become visible. Production read-only audit found zero active TRANSFER Journals before this change, so current production report amounts are unaffected.

2026-09-23 Accounting **PAYOUT-B durable payout fact + atomic Journal authority** is **MERGED / CI GREEN / MIGRATION MERGED + REVIEWED / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2485 / final head `5b37e650` / squash `662aceb4`; CI #6201 passed. User-generated migration `20260923153202_accounting_provider_payout_persistence` entered `dev` at `da7edc2b`, and SQL review confirms additive-only table/unique/index creation with no DROP, rename, backfill or enum mutation. The `AccountingProviderPayout` schema/service remain wholly inside Accounting and use only `ACCOUNTING_DB`, `AccountingJournalService` and `AccountingPeriodService`. Same-fact retry is safe, conflicting stable-ID reuse fails closed, payout-specific Journal authority revalidates the persisted fact plus active CAD PLATFORM_WALLET/BANK prerequisites inside the same Serializable transaction, and generic Journal create/update/delete cannot mutate the canonical payout fact.

2026-09-23 Accounting **PAYOUT-C Provider payout runtime/UI** is **PRODUCTION VERIFIED / NO MIGRATION IN C / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2486 / final head `cb298a3b` / squash `488f9024`; CI #6205 passed. Production is running `488f9024`, the PAYOUT-B migration is applied, and live Uber/Fantuan receipts each produced one payout fact, one balanced payout Journal and one audit without mutating statement facts. The public context graph, direct-import baseline and SCC state remain unchanged.

2026-09-23 Accounting **PAYOUT-D Provider Pending reconciliation** is **DEPLOYED / BACKEND DATA-PATH VERIFIED / UI SPOT-CHECK PENDING / READ-ONLY / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** through PR #2488 / final head `6a3dc03f` / squash `1666b3ed`; CI #6214 passed. Production `main@1666b3ed` maps the reconciliation route, fresh containers are healthy, API/Web error scans are empty, and canonical Journal reconstruction returns zero arithmetic delta for all three providers with aggregate Closing Pending 2,609,000c, Other movement 0 and zero unscoped active Pending lines. `AccountingProviderPendingReconciliationService` remains Accounting-only with no Journal writer or context-edge change.

2026-09-23 Accounting **PAYOUT-E-A bank CSV payout match preview** is **MERGED / CI GREEN / PR #2490 / MERGE `1d90e6fd` / FINAL HEAD `238a8d5b` / CI #6223 / PREVIEW-ONLY / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE**. The Accounting-local parser/service consumes existing Inbox artifacts and Accounting payout/account persistence only. It supports the verified native CIBC headerless four-column export plus bounded headered directional bank CSVs, treats Uber/Fantuan/`FIRST DATA CANADA(K)` only as provider hints, and revalidates the full active canonical payout Journal anchor before suggesting an existing payout. The Web preview exposes a session-only per-row Include/Exclude control so cross-period receipts can be omitted from the current settlement selection without touching evidence or Accounting facts. No payout/Journal writer, Orders/Payments/External implementation import, schema/migration, package, scanner allowance, public context direction or SCC change is introduced.

2026-09-23 Accounting **Provider Financial Coverage Advancement** is delivered through **PR #2501 / NO MIGRATION / NO DEPENDENCY / NO GRAPH CHANGE** on `accounting/provider-financial-coverage-advancement` from `origin/dev@d0c10099`. The new Accounting-local policy/service recomputes the inclusive `financialCompleteThrough` frontier only from latest-revision confirmed `STATEMENT` evidence with exact active canonical provider-Journal anchors and resolved Human Review when present; supporting `OTHER` evidence is not independently authoritative. The only production caller is the existing Provider Settlement execution service after READY replacement groups complete or for ALREADY_POSTED reconcile-only replay. Read/orchestration remains in the new Accounting service, while the existing Unified Inbox Core writer remains the sole Prisma mutation owner for `AccountingProviderFinancialCoverage`. No Orders/Payments/External implementation import, controller/public context edge, scanner allowance, SCC, schema/migration, dependency or Journal arithmetic change is added. Phase 9 and B2 remain closed.

Phase 3 is **PRODUCTION VERIFIED / CLOSED** for its approved scope as of 2026-09-04.
Phase 4 is **PRODUCTION VERIFIED / CLOSED** as of 2026-09-05 after the consolidated migration recovery,
deployment and active verification; its final source graph remains cycle-free under the recorded baseline.
2026-09-19 post-closeout Identity/Staff hardening is **MERGED / CI GREEN / NO MIGRATION** through PR #2418 / squash merge `1b18fb00`; PR CI #5972 passed the Architecture gate and all required API/Web checks. `StaffAdministrationService.updateStaff()` protects the existing last-active-admin invariant with a PostgreSQL/Prisma `Serializable` transaction plus whole-use-case `P2034` retry. The Staff owner/public boundary, Admin transport adapter, stable-ID contract and direct-import graph are unchanged; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty. The Admin Members STAFF/ADMIN overlap remains explicit development/test compatibility to be contracted later when membership-system testing no longer needs those identities.
Phase 8 External Channels is **SOURCE / ARCHITECTURE CLOSED** as of 2026-09-11 after consolidated Test Store verification passed for every currently exercisable capability. Financial-report live replay remains `CODE READY / LIVE TEST BLOCKED BY UBER CAPABILITY`, while Uber Production Verification, Production Store cutover and the production pilot remain separate provider gates.
Phase 9 Accounting / Reporting / Analytics Slice 0 readiness audit is complete at `origin/dev@1a69bd7d`; Slices 1-5B are merged/CI-green through PRs #2281/#2283/#2284/#2285/#2288, with Slice 5B squash merge `cbe8ad6f` after CI #5516 passed and its migration now deployed/runtime-smoke-verified on the running VM. Slice 5C readiness merged via PR #2290 / `7419c982`; 5C-A Unified Inbox Core merged via PR #2291 / `913e88aa` after CI #5526 passed; 5C-B Acquisition Cutover merged via PR #2292 / `6f1093a8` after CI #5530 confirmed the monotonic baseline Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11** with no public SCC; 5C-C Provider Financial Parsing + History merged via PR #2293 / `ce399a37` after final head `592bfdc0` passed CI #5535. Slice 5D readiness is complete, 5D-A Canonical Financial Facts Boundary is **MERGED / CI GREEN** through PR #2296 / `7f35878f`, and 5D-B0 Revenue Posting Boundary Hardening is **MERGED / CI GREEN** through PR #2297 / `124cd76c` after final head `064e098e` passed CI #5549. 5D-B1A Store Balance Liability CoA is **DEPLOYED / DB VERIFIED** through PR #2299 / squash merge `d74b2563`; final head `b4a1e0ec` passed CI #5553, and production migration `20260913010000_phase9_slice5d_b1a_store_balance_liability_coa` completed at `2026-09-13T01:54:09Z`. Post-deploy read-only verification shows 21 Accounting accounts, `account_store_balance_liability` as active CAD LIABILITY, and still 0 Journal entries/lines. 5D-B1B Canonical SALE Journal Posting Engine is **MERGED / CI GREEN** through PR #2304 / squash merge `5b35517a`; final head `551cd772` passed CI #5571: Accounting imports Orders and Loyalty only through their public financial-fact modules, maps replay-qualified SALE facts into deterministic Journal drafts, and delegates writes to the existing Accounting Journal writer. This adds an intentional public Accounting -> Orders capability edge and reuses the public Identity/Loyalty direction; CI #5571 confirmed no direct-import debt increase and no public SCC, while the legacy direct baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**. The new post service is not exposed through Controller/scheduler in B1B, so the legacy accrual route remains the only active revenue-posting entry and no dual-write/backfill is activated. The confirmed posting policies remain Points -> Sales Discount, Daily Special -> nominal/original Sales Revenue minus a separate Sales Discount, Store Balance -> liability, WECHAT_ALIPAY -> Cash, and legacy undated refund/amendment exceptions -> 5D-C. The sequence remains Unified Inbox/provider financial evidence -> canonical financial facts/revenue posting -> platform settlement/reconciliation. Clover/Uber Eats/Fantuan formal provider-financial history remains **2026-06-01**; the existing UI-managed `accountingStartDate` is the common POS/Web financial-statistics lower bound and is now configured to **2026-06-01** with `America/Toronto` Store-local semantics.
Phase 9 has since advanced through the 5D revenue/change Journal cutovers and C2 historical repair; C2 is production-verified with one documented unresolved CARD refund and final ledger totals **1228 JournalEntries / 3921 JournalLines / 1228 Audits**. Slice 6A is **MERGED / CI GREEN** through PR #2330 / `dc9a6f80`, contracting Uber report entitlement/mapping/provider UUID ownership fully behind the existing External Channels reporting boundary without changing the recorded context direction. Slice 6B is **MERGED / CI GREEN** through PR #2331 / squash merge `2f999ec0`; PR CI #5656 and post-merge CI #5657 were green. It remains a read-only provider-settlement shadow policy that reuses the existing Accounting -> Orders public financial-fact edge and Accounting-owned provider-document/Journal persistence reads, adds no new context direction or direct-import baseline, and introduces no settlement writer. The approved Uber authority split is statement-only before the real `liveOrderFactCutoverAt` and canonical Order Sales/Tax after that cutover; the 119 pre-live manually entered Uber SALE Journals are surfaced only as explicit reversal candidates, not silently hidden or deleted. Slice 6C-A1 Tip Revenue CoA provisioning is **MERGED / CI GREEN** through PR #2333 / squash merge `c468e6bd`; PR CI #5661 and post-merge CI #5662 were green, on top of the durable data-only migration merged via PR #2332 / merge commit `35de1d47`. `account_tip_revenue` is pinned as an active CAD `REVENUE` system account with no opening Journal/backfill, and the cumulative CoA migration architecture guard includes that seed. Slice 6C-A2 settlement mutation-authority hardening is **MERGED / CI GREEN** through PR #2334 / squash merge `f30275fb`; final head `b4dbdd82` passed PR CI #5667 and post-merge CI #5668. Preview v2 binds writable provider plans to globally latest revision, confirmed Inbox review evidence, explicit provider coverage and exact system-account class/currency/active facts; historical Uber reversal coverage must be unique, and parser `RECONCILIATION_ONLY` remains authoritative for Clover Tips. Slice 6C-B atomic provider settlement / historical Uber replacement writer is **MERGED / PR CI GREEN** through PR #2335 / squash merge `b3281410`; PR CI #5672 passed. Shadow authority v3 freezes original SALE Journal `idempotencyKey / idempotencyHash / version / sourceFactStableId`; the expected-plan-hash POST delegates one provider document plus every covered historical Uber reversal to one Accounting-owned Serializable replacement group and revalidates latest provider revision, confirmed review, coverage, system-account facts and historical Journal anchors inside the transaction. The execution service has no Prisma access, and no new context direction, schema/migration, scanner allowance, payout writer, revision-correction writer, Uber cutover setter or unknown-component mapping is introduced. The follow-up 6C-B live-verification PDF hardening merged through PR #2337 / `ff97871d`; PR CI #5679 and post-merge CI #5680 were green, and production is now running a later deployed head that contains this change. It replaces Accounting's handwritten PDF text decoder with local Poppler `pdftotext` and makes repeated-label money parsing skip non-money occurrences; this changes runtime extraction implementation only and leaves the architecture direct-import baseline, public context directions and SCC state unchanged. The Upload-library follow-up then removed the duplicate-lifecycle verification blocker, and the same June 2026 Uber statement was re-acquired as a fresh manual source in production. At that stage, live read-only verification confirmed `PENDING_REVIEW / PROVIDER_FINANCIAL_DOCUMENT / UBER_EATS`, successful default recognition rule `acct_recognition_uber_monthly_statement:v1`, readable Poppler Unicode including `三秦肉夹馍`, canonical parser period `2026-06-01..2026-06-30`, 28 normalized monthly-summary lines, Marketplace Fees `-61912` cents and Net Total `122285` cents, with payout sections explicitly excluded. The Inbox review follow-up keeps the same Accounting ownership and context graph while changing manual/Gmail recognition to editable classification/provider suggestions: Prisma adds `OTHER_DOCUMENT` plus nullable `AccountingInboxItem.selectedProvider`, Provider API evidence stays provider-owned, and no Journal or cross-context authority is added. Migration `20260915193047_add_other_document` persists that enum/nullable-column change; PR #2339 / squash merge `f78ae9e7` corrected stale expectations and CI #5685 passed. Provider recognition configuration then merged through PR #2340 / squash `866966a9`, with PR CI #5689 and post-merge CI #5690 green; its `AccountingProviderRecognitionMatchMode` / `AccountingProviderRecognitionRule` persistence was supplied by the user-generated `20260916002149_add_accounting_image_binary_retention` migration at `dev@3608c2e2`. Canonical provider financial mappings remain code-owned, Provider API intake bypasses editable recognition, and no new context direction, scanner allowance or Journal authority is introduced. Upload-library PR #2344 / `376cea32` and manual filename hardening PR #2346 / `03efff85` likewise remain Accounting-internal and do not change the context graph. The 6C-B ingestion and component-taxonomy gates closed with the real June statement confirmed/materialized under parser v3 and the approved finite component mappings. At the pre-replay verification stage, settlement/reversal Journals were still zero and the read-only shadow plus operator-authorization gates were satisfied; the later real June replay completion and 6D-A contraction state are recorded below.

Phase 9 Slice 6C-B.1 is **MERGED / CI GREEN / MIGRATION MERGED / PRODUCTION MATERIALIZATION VERIFIED** through PR #2351 / squash merge `a83cdce5`; final head `250875d1` passed CI #5736, and user-generated migration `20260916060832_slice6c_b1_uber_settlement_components` merged at `03df1c19`. The real June Uber statement is `CONFIRMED`, revision `1`, parser `accounting-provider-financial:v3`, with 28 normalized lines and provider coverage beginning `2026-06-01`; confirmation created zero provider-settlement/reversal Journals. Generic non-zero `OTHER / ADJUSTMENT` remains fail-closed. Slice 6C-B.2 Provider Settlement Review UI is now **MERGED / CI GREEN / DEPLOYED / REAL JUNE SHADOW VERIFIED** through PR #2354 / final head `c04677b0` / squash merge `7d0acc20`; PR CI #5747 passed. Production statement-bounded June shadow GETs returned HTTP 200 and read-only DB verification confirmed one latest CONFIRMED statement, provider draft `294164 / 294164`, Uber Pending `122285`, 83 historical SALE Journals, 83 READY reversals at `294474 / 294474`, and still zero settlement/reversal Journals. Slice 6C-B.3 Provider Settlement Operator Replay Gate is **MERGED / CI GREEN / DEPLOYED / OPERATOR GATE VERIFIED / REAL JUNE REPLAY EXECUTED + DB VERIFIED** through PR #2356 / final head `42d9e160` / squash merge `6f4e9f4d`; PR CI #5753 passed. The deployed gate reproduced the real June READY plan with visible deterministic hash, 84 prospective Journals (1 provider + 83 reversals), provider `294164 / 294164`, reversals `294474 / 294474`, and Uber Pending `122285`; final read-only pre-write verification found zero existing target settlement/reversal Journals and no changed prerequisites. That paragraph records the pre-write gate state; the later June replay was executed and DB-verified, as recorded in the 6D-A status immediately below. No Prisma/schema/migration, CoA, parser/mapping, settlement writer, provider wire, context direction or direct-import allowance changes. The expected direct-import baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty.
Phase 9 Slice 6D-A legacy provider-settlement contraction is **MERGED / PR CI GREEN / MIGRATION PRODUCTION APPLIED**. Source merged through PR #2367 / squash `895cd35b` after CI #5790 passed. Production read-only verification found exactly 1 balanced provider-settlement Journal at `294164 / 294164` cents plus 83 balanced historical Uber reversal Journals at `294474 / 294474`, while `PlatformSettlementRecord = 0` and `AccountingTransaction = 0`. The source contraction removes only the obsolete flat `PlatformSettlementRecord` / `SettlementPlatform` schema surface, its CSV importer and `PlatformSettlementRecord -> AccountingTransaction` reconciliation API/service, plus the matching Web normalized-settlement/difference consumer. User-generated migration `20260917044832_phase9_slice6d_a_drop_legacy_platform_settlement` merged at `cb384c82`, contains only the expected table/type drops, and is production-applied as of `2026-09-17T06:07:07.381114Z`. Uber report artifact visibility remains, and canonical Provider Financial / Journal settlement ownership is unchanged. No context direction or scanner allowance is added; the expected direct-import baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty.
Phase 9 Slice 7-A AccountingTransaction legacy Order/source contract contraction is **MERGED / PR CI GREEN / MIGRATION PRODUCTION APPLIED**. Source merged through PR #2369 / squash `e5997fb9` after CI #5793 passed; user-generated migration `20260917053632_phase9_slice7_a_contract_legacy_accounting_transaction_order_sources` merged at `af6fbc06` and is production-applied as of `2026-09-17T06:07:07.550296Z`. Fresh production verification before contraction found zero `AccountingTransaction` rows, zero non-null `orderId`, zero `ORDER` / `UBER` / `FANTUAN` sources and zero retired `AUTO_ORDER*` rows; closeout verification still finds `AccountingTransaction = 0`. The slice removes only the obsolete `AccountingTransaction.orderId` and `AccountingSourceType.ORDER/UBER/FANTUAN` contract plus its generic Transaction DTO/search/export/Order-validation plumbing; active `AccountingJournalSource.ORDER`, Expense-backed `AccountingTransaction`, `MANUAL/OTHER`, canonical owner-fact reads, Journal writers and settlement authority stay intact. Migration review confirms the enum is replaced with `MANUAL / OTHER` through an explicit cast and then `AccountingTransaction.orderId` is dropped, with no unrelated schema drift. `assertNoLegacyOrderRevenueAccrual()` remains until the separate generic single-entry income mutation surface is contracted. No new context edge or scanner allowance is introduced; expected baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty.
Phase 9 Expense Review Slice is **MERGED / PR CI GREEN / MIGRATION PRODUCTION APPLIED** through PR #2372 / squash `38984b1a`; PR CI #5804 passed. The user-generated migration `20260917122856_phase9_expense_payment_allocations` merged at `9d14212d`, matches the authorized empty-Accounting contraction, and is production-applied as of `2026-09-17T13:13:54.978117Z`: it drops the retired `AccountingExpenseDocument.accountId` FK/index/column and creates Accounting-owned `AccountingExpensePaymentAllocation` persistence. Closeout verification still finds `AccountingExpenseDocument = 0` and `AccountingTransaction = 0`. Category split Transactions remain Expense/category facts and payment account ownership is represented only by allocations. The Web review/manual-entry changes remain adapter-only. No new context direction, public edge, direct-import allowance or scanner-baseline change was introduced; Accounting remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, with public SCC empty.

Phase 9 Slice 7-B Accounting actor/stable-user identity contraction is **MERGED / PR CI GREEN / CORRECTED RENAME MIGRATION PRODUCTION APPLIED** through PR #2375 / squash `141fd362`, with the corrected migration merged in PR #2376 / squash `412dc66b`; CI #5817 and #5819 passed. The source distinguishes human-only persisted `*UserStableId` fields from the Journal/Audit actor-reference space that legitimately contains either a user stable ID or registered `system:*` actor key. The originally unsafe DROP+ADD migration was confirmed unapplied in production before correction; the corrected value-preserving rename migration is now production-applied as of `2026-09-17T17:56:38.422201Z`, and read-only schema verification shows only the target ActorRef/UserStableId column names. Slice 7-C Accounting application/public contract Prisma-type contraction is **MERGED / PR CI GREEN / DEPLOYED / NO MIGRATION** through the same PR #2376 / squash `412dc66b`. Slice 7-D Accounting -> Orders paid-dimension reporting boundary contraction is **MERGED / PR CI GREEN / POST-MERGE CI GREEN / DEPLOYED / NO MIGRATION** through PR #2377 / final head `243e2b21` / squash `d616cef5`; PR CI #5822 and post-merge CI #5823 passed. Accounting removes its final direct `Prisma Order` read and consumes an Orders-owned public paidAt/totalCents dimension projection that preserves the old no-status-filter semantics and is explicitly non-canonical for revenue. The Slice 7 closeout tail strengthens the regression to scan all Accounting production source for contracted foreign-owner Prisma delegates and is now **MERGED / CI GREEN / SOURCE CLOSED** through PR #2379 / squash `17b48d7c` after PR CI #5828 passed. Accounting already has approved public owner-fact edges, so no new context direction, scanner allowance or SCC is introduced; authoritative baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty. Generic `POST /accounting/tx` mutation semantics remain a later Slice 8A contraction decision rather than a Slice 7 identity/Prisma blocker.

Phase 9 Slice 8A backend cleanup is **MERGED / CI GREEN / SOURCE CLOSED / NO MIGRATION**. Slice 8A-1 Period + Journal merged through PR #2380 / squash `8bc1f77e` after CI #5834; 8A-2 Expenses / Inbox / Chart / settlement-read split through PR #2381 / `eaff4c0a` after CI #5840; 8A-3 generic single-entry Transaction contraction through PR #2382 / `14caf98a` after CI #5843; 8A-4 Financial Reports canonical fact cutover through PR #2383 / `66a1873b` after CI #5847; and 8A-5 Controller vertical split + closeout guard merged through PR #2384 / squash `bd09197d` after CI #5851. The god `AccountingController` and generic authenticated `/accounting/tx` mutation surface remain absent; Journal, Period, Chart, Expense/Inbox, Provider Settlement and Financial Reports are explicit capabilities, and twelve authenticated Accounting controllers are pinned by architecture regression. The approved sequence is now **8P Payroll -> 8B Accounting Web vertical-contract cleanup -> Phase 9 closeout**. The last confirmed direct-import baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Phase 9 Accounting Inbox Expense Review currency/prefill/layout follow-up is **MERGED / CI GREEN / NO MIGRATION** through PR #2385 / squash `6d216eab`; exact dev head `6d216eabed5d45ed2ed61e1c02293130c3fdb0d9` passed CI #5855 across Architecture and all API/Web gates. It remains Web-adapter-only: the editable currency initializes to CAD, recognized totals are operator-assist prefills, foreign/ambiguous evidence is visibly warned rather than silently converted, and payment allocations are presentation-reordered without changing Accounting persistence or validation. No context direction, public edge, direct-import allowance, scanner allowance, SCC or baseline change was introduced.

Phase 9 Slice 8P-A Payroll readiness/schema contract analysis is **MERGED / ANALYSIS CLOSED / NO MIGRATION** through PR #2386 / squash `5e968136`. Slice 8P-B1 Payroll schema/contracts foundation is **MERGED / STRUCTURAL MIGRATION PRESENT IN DEV**: source merged through PR #2387 / `6dae3bd8`, duplicate effective-date indexes were removed in `2110e508`, and the reviewed additive `20260918120954_phase9_payroll_b1_foundation` migration is present at dev head `963485a8`. Slice 8P-B2 Ontario statutory calculator is **MERGED / CI GREEN / NO MIGRATION** through PR #2388 / squash `bf175d2a`; final head `f6de240b` passed CI #5864. Slice 8P-B3 Payroll lifecycle + canonical YTD API is **MERGED / CI GREEN / COMPANION MIGRATION MERGED** through PR #2389; final head `dc48ea9a` passed CI #5868. Slice 8P-C Payroll operator UI + Pay Statement PDF is **MERGED / CI GREEN / NO PRISMA MIGRATION** through PR #2390 / final head `54c82a1c` / squash `b252382d`; CI #5877 passed all Architecture/API/Web gates and the user-generated pnpm lockfile passed frozen install. Slice 8P-D1 Payroll accrual Journal posting is **MERGED / CI GREEN / PAYROLL COA DATA MIGRATION MERGED** through PR #2391 / final head `266a91de` / squash `3bae5682`; CI #5884 passed Architecture/API/Web gates. D1 adds Payroll-owned accrual authority and the atomic `APPROVED -> POSTED` path through the existing Accounting Journal writer; reviewed data-only migration `20260918185000_phase9_slice8p_d0_payroll_coa` provisions the seven active CAD Payroll control accounts and the cumulative CoA guard pins them to TypeScript defaults. Slice 8P-D2 employee net-pay settlement is **MERGED / CI GREEN / COMPANION MIGRATION MERGED** through PR #2392 / final head `3e821f7f` / squash `6b1d2dcd`; reviewed additive migration `20260918200458_phase9_slice8p_d2_payroll_employee_payment` is in `dev`, PR CI #5888 passed after the stale architecture assertion was corrected, and post-merge CI #5889 passed all required gates. D2 adds one-full-settlement `PayrollEmployeePayment` persistence, owner-specific `payroll.employee-payment.v1` authority and an atomic liability-clearing Journal: debit net-pay payable, credit the selected active CAD BANK/CASH account, with amount forced to frozen `PayrollRun.netPayCents`. The API exposes GET/POST settlement routes and the Payroll UI exposes only account/date/reference, never an editable amount. Slice 8P-D3-A CRA remittance calendar policy is **MERGED / CI GREEN / NO MIGRATION** through PR #2393 / final head `58204478` / squash `73a70839`; PR CI #5891 and post-merge CI #5892 passed all required gates. It adds only versioned pure `CA-CRA-REMIT-2026-V1` payday→period/due-date derivation with Ontario-applicable CRA 2026 working-day/holiday handling. Slice 8P-D3-B1 CRA remittance persistence + canonical preview is **MERGED / CI GREEN / COMPANION MIGRATION MERGED** through PR #2394 / final head `f35249af` / squash `95cfbf70`; reviewed migration `20260918215432_phase9_slice8p_d3_cra_remittance` is in `dev`, PR CI #5897 and post-merge CI #5898 passed all required gates. Slice 8P-D3-B2 CRA remittance settlement / Journal / employer UI is **MERGED / PR CI GREEN / NO MIGRATION** through PR #2395 / final head `057330af` / squash `ccc76515`; PR CI #5901 passed all required API/Web/Architecture gates. It posts server-authoritative `payroll.cra_remittance.v1` liability settlement from immutable included-run evidence and retains BANK-only payment authority. Slice 8P-D4-B posted-run reversal authority + canonical YTD is **MERGED / CI GREEN / COMPANION MIGRATION MERGED** through PR #2396 / final head `ef0953ff` / squash `a9956fe7`; CI #5905 passed API/Web/Architecture gates and reviewed migration `20260918235731_phase9_slice8p_d4b_payroll_reversal_evidence` is in dev. It adds `payroll.run.reversal.v1` as an exact STANDARD inverse of D1 accrual, blocks reversal after EmployeePayment/CRA settlement or later finalized Payroll, and rebuilds REVERSED YTD as explicit `+ original / - reversal` effects; D4-D below supersedes the pre-production pay-date Journal timing so accrual/reversal period locks follow frozen `periodEnd`. Slice 8P-D4-C correction chain + operator workflow is **MERGED / CI GREEN / NO MIGRATION** through PR #2397 / final head `10b21117` / squash `c5ca3e1c`; CI #5908 passed all required gates. Correction creation is linear from the latest REVERSED predecessor, exposes only predecessor stable identity, freezes correction period/pay-date/store identity, reuses the normal calculate/approve/post pipeline, and completes reversal/correction controls in the Payroll UI. Slice 8P-D4-D Payroll accrual-date semantic correction is **MERGED / CI GREEN / NO MIGRATION** through PR #2399 / final head `143413ef` / squash `169017df`; PR CI #5915 and post-merge CI #5916 passed. Payroll accrual/reversal Journal `occurredAt` derives from frozen `PayrollRun.periodEnd`, while statutory calculation/YTD/CRA policy remains payday-based and employee/CRA settlements remain actual-payment-date based. During 8P-E controlled production verification on 2026-09-19, the accrual Journal posted correctly to `2026-06-30`; the Pay Statement financial/YTD content and export audit were correct, but the footer overflowed alone onto page 2. PR #2403 final head `41c358f0` passed PR CI #5930, squash-merged as `c8f7a6d8`, and post-merge CI #5931 passed; the deployed one-page PDF was then production re-verified. The same PR corrected employee-create feedback/selection without adding a name-uniqueness rule or changing Payroll semantics. The follow-up PR #2405 / final head `ba672c19` squash-merged as `01e38a2a`; PR CI #5938 and post-merge CI #5939 passed, the change is deployed, and the UI slice is **PRODUCTION VERIFIED / CLOSED / NO MIGRATION**. Production verification confirmed sticky employee context/run isolation, MONTHLY next-period prefill with manual-edit preservation, summary-first Employees/Year Opening maintenance, and employer-level CRA isolation. The Runs adapter derives the presentation-only next-period suggestion from the latest POSTED run while leaving `payDate` operator-confirmed and refusing to advance past unfinished/reversed payroll. This UI closeout does not close overall Payroll 8P-E: CRA-remittance settlement remains intentionally deferred to the next real remittance, and posted-run reversal/correction remains separate closeout evidence. It introduces no context direction, public edge, direct-import/scanner allowance, schema/migration, API contract or financial-semantic change. Expected baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Phase 9 Slice 8B readiness audit is **COMPLETE / READY FOR SOURCE IMPLEMENTATION / NO MIGRATION** against the post-#2405 dev state. The backend vertical/controller split is already stable; the remaining work is Web transport-contract consolidation. Current browser debt consists of duplicated page/feature-local Accounting HTTP DTOs, Inbox wire/UI-model mixing, Settlement -> Inbox UI-model coupling, repeated Report/Dashboard/Sales shapes, Payroll wire/helper mixing, and the deliberately retained Audit `operatorUserId` Web compatibility label. Approved implementation order is **8B-A Audit + contract foundation -> 8B-B Inbox/Expense/Settlement -> 8B-C Reports/Dashboard/Sales/Settings -> 8B-D Payroll -> 8B-E contract guard/closeout**. No Prisma/schema/migration, dependency manifest, Accounting route-set expansion, financial semantic, context direction, scanner allowance or SCC change is planned; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Slice 8B-A Audit Web contract foundation is **MERGED / PR CI GREEN / NO MIGRATION** through PR #2408 / final head `7f6acd8d` / squash `c448ad60`; CI #5947 passed Architecture and all API/Web lint/build/strict/tests after a formatting-only retry from #5946. The Audit browser DTO lives under the Accounting Web contract surface, the HTTP filter/response identity is canonical `operatorActorRef`, and the Slice 7-B `operatorUserId` response remap is removed. No route path, persistence, financial semantics, package dependency or architecture edge changed; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Slice 8B-B Inbox / Expense / Settlement Web contracts is **MERGED / PR CI GREEN / NO MIGRATION** through PR #2409 / final head `0ba43612` / squash `a810b524`; CI #5949 passed Architecture and all API/Web lint/build/strict/tests. Inbox wire DTOs, shared chart/account shapes, Expense document responses and provider-settlement responses now live under the Accounting Web contract surface; `inbox-model.ts` is UI-only, Expenses no longer carries page-local wire copies, and Settlement production sources no longer depend on the Inbox UI model or the deleted `settlement-model.ts`. No API response/route behavior, persistence, Journal/Expense/Inbox/provider-settlement semantics, package dependency, context direction or scanner allowance changed; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Slice 8B-C Reports / Dashboard / Sales / Settings Web contracts is **MERGED / PR CI GREEN / NO MIGRATION** through PR #2410 / final head `5c0a14ea` / squash `2b01ef82`; CI #5951 passed Architecture and all API/Web lint/build/strict/tests. Canonical P&L/cashflow/account-balance/dashboard responses and the Orders-owned non-canonical paid-total dimension slice now use a shared Web report contract; Settings reuses chart contracts and moves automation/period-close and Inbox provider-recognition wire types out of components. No report calculations, Orders reporting semantics, automation/period behavior, API route/response behavior, persistence, package dependency, context direction or scanner allowance changed; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Slice 8B-D Payroll first-class Web contracts is **MERGED / PR CI GREEN / NO MIGRATION** through PR #2411 / final head `a9bf76aa` / squash `6efa70ab`; CI #5953 passed Architecture and all API/Web lint/build/strict/tests. Payroll employer/employee/config/run/YTD/Year Opening/employee-payment/CRA-remittance wire facts now live in `contracts/payroll.ts`; browser parsing/formatting lives in `payroll/payroll-ui.ts`; the mixed `payroll-types.ts` is deleted; and Payroll payment/remittance account reads reuse the Accounting chart contract. No statutory formula, Payroll posting/payment/remittance policy, API route/response behavior, persistence, package dependency, context direction or scanner allowance changed; baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Slice 8B-E Accounting Web contract architecture guard + 8B source closeout is **MERGED / CI GREEN / PRODUCTION DEPLOYED / NO MIGRATION** through PR #2412 / final head `8163a8e0` / squash `11bf2589`; PR CI #5955, post-merge CI #5956 and dev verification CI #5957 all passed. At the 8B-E deployment point production `main` ran `11bf2589`; the later Phase 9 closeout fixes/evidence advanced production to `dbea68f3`. The last inline Inbox delete response and Reconciliation-local Uber report DTO moved to the Accounting contract surface. The recursive Web guard requires named `/accounting/*` `apiFetch<T>` responses to be imported from `contracts/*`, rejects inline/page-local response DTOs, keeps Inbox/Payroll UI-only modules private to their verticals, keeps deleted mixed-model files absent and pins Audit `operatorActorRef`. Source-closeout counts are page-local named Accounting response ownership **0**, inline response DTOs **0**, Settlement -> Inbox UI-model imports **0**, and Audit legacy Web label **0**. No runtime semantics, persistence, package dependency, context direction or scanner allowance changed. Final baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

Phase 9 overall is **PRODUCTION VERIFIED / CLOSED**. The §18.21 five-Order cleanup was operator-executed and independently verified read-only: target Orders/events/Loyalty/Accounting facts are gone, the ADMIN test LoyaltyAccount is restored to zero test balances, global Journal debit/credit parity remains exact, and orphan/duplicate source-fact checks are zero. PR #2414 / squash `5717a568` fixed the Accounting date-only report timezone bug; PR #2415 / squash `dbea68f3` recorded the post-cleanup evidence; production `main` is now `dbea68f3`. The operator actively verified Toronto range `2026-09-01..2026-09-18` at **$1,906.93**, matching the canonical Journal projection. The 2258-cent historical exception remains fail-closed, Payroll 8P-E retains explicitly deferred real CRA-remittance and posted-run reversal/correction evidence, production period-close remains source/CI-characterized, and Uber July/provider-report completion remains a provider-evidence gate rather than architecture debt.

2026-09-21 Post-modularization Accounting Document Recognition Reliability Slice A is **MERGED / CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2442 / squash `994f5a67`. It restores the existing Inbox Core successful-ParseRun `resultHash` invariant for structured-expense CSV and ambiguous provider-recognition CSV by reusing Accounting-owned deterministic JSON hashing. CSV parsing/classification, batch fail-closed behavior, Provider API routing, persistence ownership and Journal authority are unchanged. No new context direction, public edge, direct import, architecture allowance or SCC is introduced; the closed modularization baseline remains unchanged.

2026-09-21 post-modularization Accounting Document Recognition Reliability Slice B is **MERGED / PR CI GREEN / NO MIGRATION / NO GRAPH CHANGE** through PR #2443 / squash `6e89bc3b`. It implements ordinary Expense source-amount reconciliation plus auditable final-booking correction entirely inside Accounting. Poppler/Textract Expense extraction exposes fail-visible `MATCHED / MISMATCH / INSUFFICIENT` financial consistency, geometry-backed native-PDF amount pairing, and a Bell-style regression preventing HST/discount mispairing. Machine extraction remains immutable/read-only; the existing Expense booking fields remain the editable operator authority, and final confirmation records machine values, booked values, corrected-field names, operator and timestamp in `ExpenseDocument.extractionJson.bookingReview` plus a `CONFIRM_EXPENSE_BOOKING` audit entry. The earlier Expense review-table prototype was removed before merge, so there is no Prisma schema delta, cross-context capability direction, direct import, scanner allowance or SCC change. The authoritative Accounting direct-import baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty; Phase 9 remains closed.

2026-09-21 post-modularization Accounting Slice C0 Expense Journal canonicalization is **MERGED / CI GREEN / READ-ONLY / NO MIGRATION / NO GRAPH CHANGE** through PR #2444 / squash `93e755d6`; final head `e953cf13` passed CI #6072. Production readiness was rechecked after the operator cleanup of the accidental Bell Expense: retained target ExpenseDocument/AccountingTransaction/Journal rows are all zero, while the source Inbox returned to `PENDING_REVIEW` with ParseRun evidence preserved. C0 adds only an Accounting-owned pure Expense->Journal policy plus authenticated shadow-preview transport/service. Canonical mapping is debit `account_general_operating_expense` with category dimension, debit `account_hst_recoverable`, and credit only reviewed CAD payment allocation accounts; missing allocation fails closed as `MISSING_PAYMENT_ALLOCATION`. Preview reports deterministic `READY / BLOCKED / ALREADY_POSTED`, draft hashes and range `planHash` without writing Journal, changing Expense confirmation, reports, `AccountingTransaction` mutations, schema, package dependencies, context directions, scanner allowances or SCC state. The authoritative baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, public SCC empty.

2026-09-21 Accounting Document Recognition original Slice C Inbox pre-confirm UX closeout is **MERGED / CI GREEN / WEB-ONLY / NO MIGRATION / NO GRAPH CHANGE** through PR #2445 / final head `3cd7e645` / squash `da77b9a5`; final PR CI #6074 passed all required API/Web checks. It completes the originally audited A/B/C work package by showing recognition confidence in the Expense pre-confirm summary, explaining that opening Expense review does not post anything, surfacing the irreversible effects of final Expense confirmation and Provider Financial confirmation before the user acts, and labeling manual-upload evidence as `未确认 · 可永久删除` versus `已确认 · 受保护`. Existing backend confirmation/materialization/deletion semantics are unchanged. The previously merged Expense Journal C0 shadow preview is a separate future-roadmap readiness tool and is not part of this original Slice C scope; no C1 Journal cutover is started by this closeout.

2026-09-21 post-modularization Accounting Document Recognition Slice 3V-A is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2439 / squash `0d6909bb`; final head `8c67ffc4` passed PR CI #6054 and merged-head CI #6055 passed API/Web. Native-PDF usability classification, persisted routing evidence, Poppler layout verification and the provider-financial v5 fail-closed rule remain entirely inside Accounting and are pinned by the existing Prisma-free Accounting architecture guard. No new cross-context import, public capability direction, scanner allowance, schema/migration, package/runtime dependency or public SCC was introduced.

2026-09-21 post-modularization Accounting Document Recognition Slice 3V-B is **DEV MERGED / CI GREEN / PRODUCTION VERIFICATION PENDING / NO GRAPH CHANGE** through PR #2440 / squash `0ac9117f`; final head `3c5c0400` passed PR CI #6057 and merged-head CI #6058 passed API/Web. `SCAN_CANDIDATE` PDFs replace the raw-PDF Textract fallback with Accounting-owned bounded `pdfinfo` + sequential `pdftocairo` rasterization and synchronous Textract image-page OCR; only LINE text/confidence/geometry is merged into PDF-level extraction with original page identities, while AnalyzeExpense semantic fields remain outside provider authority. Whole-document page/resource/line failures fail closed before provider parsing. Provider API remains on its existing CSV-owned path, receipt-image recognition is unchanged, and the two new PDF adapters are pinned as Prisma-free Accounting boundaries. No new cross-context import, public capability direction, scanner allowance, compatibility path, schema/migration, package/runtime dependency or public SCC is introduced. The authoritative Accounting direct-import baseline therefore remains Foundation **1** / External **1** / Identity **2** / Runtime **4**, total **8**, with public SCC empty. Phase 9 remains closed.

A separate post-modularization Accounting product roadmap exists at `ACCOUNTING_PRODUCT_ROADMAP.md`. Its repository-wide start gate is now **SATISFIED** after Identity/Staff atomicity PR #2418 and the final modularization closeout; it must not reopen Phase 9. Its approved sequence is Expense -> canonical Journal contraction, canonical Sales Analytics, Trial Balance, then the zero-opening **资产负债变动表 / Balance Movement Statement**; a formal Balance Sheet waits for a later real fiscal-year opening balance. Execution remains subject to a fresh Slice A readiness audit and normal review/authorization/PR/CI delivery.
Slice 6 merged via PR #2157 with final PR head `8547b46c`, squash merge `b91afb6a`, and
CI #5070 green; focused Uber menu item availability OFF -> ON, temporary suspension /
recovery, and option availability OFF -> ON verification were completed successfully.
Slice 2C remains explicitly DEFERRED and is not represented as completed by this
closure.

This snapshot records the **remaining direct cross-context import debt** enforced
by `tools/architecture/context-baseline.json` after Phase 3 closure plus the merged
post-closeout ownership/scanner hardening tail in PR #2160. Test files and registered
composition roots are excluded. Imports through `public-api`, `contracts`, `ports`,
`@shared/foundation`, `@shared/menu`, or `@shared/order` are approved public-contract
traffic and do not consume the debt counts below.

The CI architecture scanner is authoritative for the exact source scan. This file is
the human-readable working snapshot and must be refreshed at every modularization
boundary change. PR #2160 merged to `dev` as `3a20c8c5`; GitHub Actions CI #5080 passed
on final PR head `27b57f99`. The timed Store pause codec change has not yet been recorded
as production smoke-verified, so this document claims merged/CI evidence only for that
tail.

## Phase 3 Slice 6 cycle audit and contraction

Static closeout review found one public-contract cycle that the previous scanner
could not reject because public imports were counted separately from direct debt:

`catalog-pricing-offers -> external-channels -> catalog-pricing-offers`

Slice 6 first adds a strongly-connected-component cycle gate over public dependency
pairs that are not still grandfathered by an explicit legacy direct-import allowance.
The same slice then contracts the exposed cycle at source: Catalog availability
orchestration now supplies publication and suspend-window facts to the Uber public
availability command, while Uber menu wiring/API/worker composition no longer imports
Catalog availability surfaces. The reverse `external-channels -> catalog-pricing-offers`
public edge is therefore removed in source; the intended remaining availability
coordination direction is `catalog-pricing-offers -> external-channels` through the
Uber public capability. The first remote cycle-gate run additionally surfaced a
pre-existing public SCC among Catalog / Orders / Identity / Messaging. Because those
edges predate Slice 6, they are now captured as `legacyPublicCycleComponents`
contraction-only debt: they may shrink but cannot gain a new context or internal edge.
GitHub Actions CI #5070 passed on final PR head `8547b46c`; the Architecture gate found
no new direct pair and no new/expanded public-contract cycle. PR #2157 merged to `dev`
as `b91afb6a`, and the affected Uber availability flows were then actively verified.
No local scanner execution is claimed here.

## Post-closeout tail — monotonic guards and Store temporary-closure ownership

PR #2160 is **MERGED / CI GREEN**. It contracts the remaining
`brand-store -> store-operations-pos-print` direct import from `1 -> 0`. The timed
`temporaryCloseReason` codec (`buildAutoPauseReason` / `parseAutoPauseReason`) is now
implemented once under Brand/Store and exposed through `store/public-api.ts`; POS uses
that owner surface instead of owning the persistence format, while `StoreStatusService`
no longer imports POS internals. Existing encoded values and pause/resume semantics are
unchanged, with focused codec characterization coverage added.

The architecture scanner is hardened at the same time so legacy debt can only move
monotonically downward. A direct-import allowance whose observed count falls below its
baseline now fails as stale until the same PR lowers/removes the allowance. Likewise a
`legacyPublicCycleComponents` entry must exactly match the currently detected SCC
contexts and internal public edges; if the SCC shrinks or disappears, the old superset
baseline fails as stale. This prevents a previously removed direct edge or public-cycle
edge from being re-authorized later by an obsolete baseline. Initial CI #5078 exercised
that guard and exposed seven stale numeric allowances; the follow-up normalized those
allowances to the observed source counts, and final CI #5080 passed on PR head
`27b57f99` before squash merge `3a20c8c5`. No local scanner/lint/build/test run is
claimed. A POS timed-pause -> Uber status -> manual recovery smoke verification remains
to be recorded separately if/when exercised.

## Context map

| # | Context | Current paths |
|---:|---|---|
| 1 | architecture-foundation | `apps/api/src/common`, `libs/foundation` (`@shared/foundation`) |
| 2 | brand-store | `homepage`, `location`, `store` |
| 3 | catalog-pricing-offers | `application/menu`, `coupons`, `menu`, `promotions`, `libs/shared` |
| 4 | identity-customer-benefits | `admin`, `auth`, `benefits`, `loyalty`, `membership`, `phone-verification` |
| 5 | commerce-orders-fulfillment | `deliveries`, `orders`, `libs/order` |
| 6 | payments-clover | `clover`, `orchestration`, `payments` |
| 7 | store-operations-pos-print | `pos`, `tools/printer-server` |
| 8 | external-channels | `integrations` |
| 9 | messaging-notifications | `email`, `messaging`, `notifications`, `sms` |
| 10 | accounting-reporting-analytics | `accounting`, `analytics`, `reports` |
| 11 | web-pwa | `apps/web/src` |
| 12 | runtime-data-ci-ops | Prisma, data retention, CI, ops and architecture tooling |

## 2026-09-19 repository-wide final modularization tail audit

Status: **READ-ONLY AUDIT COMPLETE / NO MODULARIZATION-BLOCKING OWNER OR BOUNDARY TAIL IDENTIFIED**. No local scanner/lint/build/test command was run for this audit; the next reviewed PR CI remains authoritative for machine counts.

The historical direct-import limits below are monotonic scanner ceilings and migration evidence, not a requirement to manufacture a zero-count graph. The final audit classifies composition-only Nest module wiring, owner-local Prisma/infrastructure usage and narrow infrastructure utilities as legitimate seams when they do not leak another context's business implementation or create a public SCC.

The Admin Members `POST /admin/members/:userStableId/ban` path was explicitly reviewed rather than hidden. `AdminMembersController` intentionally exposes the membership-management surface to ADMIN/STAFF, `AdminMembersService.listMembers()` intentionally does not filter `User.role`, and `AccountSecurityAdministrationService.setAccountStatus()` therefore supports member-system testing with STAFF/ADMIN identities. This is a deliberate development/test compatibility overlap while the membership system still needs those accounts for end-to-end verification, not a current modularization owner-debt blocker. It is also not the canonical Staff-administration path: normal Staff role/status administration continues to use `StaffAdministrationService` and its last-active-admin invariant. Once STAFF/ADMIN identities are no longer required for membership-system testing, a separately reviewed cleanup should restrict Member list/status mutation to customer/member identities and retire this testing overlap.

The following are **not** reopened as generic modularization debt:

- `payments.pos-card-legacy.v1` and `payments.web-checkout-v1.v1` remain explicit provider/cutover compatibility gates. Their removal depends on Clover device/production-merchant/settlement evidence and must not be accelerated merely to empty the compatibility register.
- The retained Orders -> Loyalty/Membership concrete mutation seam is bounded to the existing cross-owner atomic transaction. Splitting it or exporting `Prisma.TransactionClient` would weaken ownership/atomicity; absent a separately justified unit-of-work redesign, it is accepted as a transaction-composition seam rather than a zero-count target.
- POS -> Auth/Uber module composition plus POS-owned Prisma persistence, and External Channels -> Runtime/Foundation/Auth infrastructure/composition dependencies, remain legal composition/infrastructure seams already classified by their Phase closeouts. They should not receive facades whose only purpose is reducing counters.
- The former Phase 2 Store-status reverse helper tail is already closed: `parseAutoPauseReason` / `buildAutoPauseReason` are Brand/Store-owned and POS consumes them through `store/public-api.ts`. The former closed-compat annotation loophole is also closed; production source contains no active `@compat brand-store.default-store-identity.v1`, and the remaining occurrence is the architecture test that rejects its return.

The separate Commerce/Fulfillment **L3 reliability** tail is now source-implemented as a direct replacement: Orders owns the durable `OpsEvent` dispatch journal/processor and ADMIN+MFA reconciliation, Messaging continues to provide the existing Email-first / SMS-fallback delivery-dispatch alert capability, Web/Admin is only the operator adapter, and provider execution still crosses only the existing Deliveries public port. The private `order.paid.verified` / `OrderEventsBus` path is deleted rather than retained behind a flag. Provably safe failures receive up to 3 automatic retries; UNKNOWN remains fail-closed. This changes no context direction, public SCC or owner assignment and therefore does not reopen the closed modularization program. Printer-agent workspace packaging, the no-op `NotificationProcessor`, and similar dead/ops hygiene are likewise not owner-boundary blockers.

Therefore the repository-wide modularization tail is **fully dispositioned and CLOSED at the source/architecture level** after Staff atomicity PR #2418 passed reviewed CI #5972 and merged as `1b18fb00`: no remaining historical baseline count should be reduced solely for numeric cleanliness. The Admin Members STAFF/ADMIN overlap is an explicitly deferred development/test compatibility cleanup, the two Payment compatibilities remain provider/cutover gates, and Uber Direct durable dispatch is separate reliability work with production verification still pending, not a modularization blocker.

## Historical monotonic direct-import baseline

Counts are scanner allowance ceilings captured during the migration. Absence from the table means
there is no recorded direct-import allowance for that source context; any new
pair fails CI. Later Phase entries below record monotonic contractions and supersede these ceilings as evidence of current source shape.

| Source | Remaining direct targets |
|---|---|
| architecture-foundation | none |
| brand-store | architecture-foundation 2; runtime-data-ci-ops 3 |
| catalog-pricing-offers | architecture-foundation 2; identity-customer-benefits 3; runtime-data-ci-ops 10 |
| identity-customer-benefits | architecture-foundation 13; brand-store 4; commerce-orders-fulfillment 1; external-channels 1; runtime-data-ci-ops 10; store-operations-pos-print 4 |
| commerce-orders-fulfillment | architecture-foundation 8; identity-customer-benefits 2; runtime-data-ci-ops 10 |
| payments-clover | architecture-foundation 15; commerce-orders-fulfillment 1; identity-customer-benefits 13; messaging-notifications 2; runtime-data-ci-ops 8; store-operations-pos-print 2 |
| store-operations-pos-print | external-channels 1; identity-customer-benefits 1; runtime-data-ci-ops 5 |
| external-channels | architecture-foundation 2; identity-customer-benefits 2; runtime-data-ci-ops 23 |
| messaging-notifications | architecture-foundation 3; runtime-data-ci-ops 6 |
| accounting-reporting-analytics | architecture-foundation 1; external-channels 1; identity-customer-benefits 2; runtime-data-ci-ops 6 |
| web-pwa | none; cross-context shared contracts use registered public aliases |
| runtime-data-ci-ops | none; registered composition-root wiring is excluded |

2026-09-11 Phase 9 Slice 1 is **MERGED / CI GREEN** through PR #2281 / squash merge `f529f470`; final head `974066e7` passed CI #5494 after an initial Prettier-only lint follow-up. The three Accounting/Reports/Analytics controllers now consume `SessionAuthGuard`, `RolesGuard` and `Roles` through `auth/public-api.ts`, while the two existing `AuthModule` Nest composition seams remain direct. The monotonic baseline contracts `accounting-reporting-analytics -> identity-customer-benefits` **11 -> 2**, reducing total Accounting/Reporting/Analytics direct debt **25 -> 16**. Focused architecture coverage prevents the implementation-path imports from returning. No route, role, Prisma/schema/migration, accounting/revenue, Uber reporting, Web Clover, dependency or compatibility behavior changes; public SCC remains empty.

2026-09-11 Phase 9 Slice 2 is **MERGED / CI GREEN** through PR #2283 / squash merge `b35890d8`; final head `d6518ba1` passed CI #5500 after test-only lint/Prettier follow-ups. It adds characterization for ledger CRUD/idempotency/optimistic locking/audit evidence, month close/reopen/year-lock semantics, atomic Expense split writes, current provisional `Order.totalCents` revenue accrual, Accounting Uber financial-report request windows, and Reports KPI/timezone behavior. Production imports and ownership are unchanged, so `accounting-reporting-analytics` remains Foundation **3**, Orders **1**, External **1**, Identity **2**, Runtime **9**, total **16**, with `legacyPublicCycleComponents=[]`.

2026-09-11 Phase 9 Slice 3 is **MERGED / CI GREEN** through PR #2284 / squash merge `0f37901a`; final head `4399c841` passed CI #5503 after one Prettier-only follow-up. Ledger create/update/soft-delete and month close/reopen/year lock now execute period-state checks, financial mutation and audit evidence inside one Accounting-owned Prisma `Serializable` transaction with three-attempt `P2034` retry. Manual/inbox Expense split writes use the same atomic-write policy; split CREATE evidence is recorded atomically, inbox replacement records DELETE evidence for replaced ledger rows, and inbox status is re-read in-transaction to prevent concurrent double-confirmation. Architecture remained Foundation **3**, Orders **1**, External **1**, Identity **2**, Runtime **9**, total **16**, with `legacyPublicCycleComponents=[]`.

2026-09-11 Phase 9 Slice 4 is **MERGED / CI GREEN** through PR #2285 / squash merge `e3a3785d`; final head `f38d8feb` passed CI #5507 across API and Web. Reporting owns a projection-ready `REPORTING_ORDER_FACTS_QUERY` outbound contract, while Orders owns the public `ORDER_REPORTING_FACTS_READER` that executes existing Order/OrderItem persistence queries and decodes immutable `componentsJson` before facts cross the boundary. `ReportsModule` is a registered composition root for Orders -> Reporting wiring. Homepage depends on its own `HOMEPAGE_SALES_RANKING_QUERY`; `HomepageContentModule` is the registered composition root that adapts Reporting top-items into that Brand-owned port. The baseline contracts Accounting/Reporting/Analytics -> Orders **1 -> 0**, Accounting/Reporting/Analytics -> Runtime **9 -> 7**, Brand -> Accounting/Reporting/Analytics **2 -> 0**, and Brand -> Runtime **4 -> 3**; Accounting/Reporting/Analytics direct debt is Foundation **3**, External **1**, Identity **2**, Runtime **7**, total **13**. CI #5505 correctly rejected the initial Brand -> Reporting SCC, CI #5506 confirmed its removal and then stopped on Prettier-only lint, and final CI #5507 passed with `legacyPublicCycleComponents=[]`. No Reporting projection tables, migration/backfill/replay worker, Revenue Posting semantics, Uber provider behavior or Web Clover code was introduced.

2026-09-12 Phase 9 Slice 5 planning is **DESIGN-ONLY / NO GRAPH CHANGE**. The approved direction inserts a minimal double-entry Accounting core before canonical Revenue Posting, treats provider financial documents as settlement/reconciliation evidence rather than flat income rows, and now defines historical **Clover/Uber Eats/Fantuan** financial coverage from **2026-06-01**. The future Accounting Inbox reuses the existing nightly Gmail ingestion boundary with UI-managed trusted senders and content-based document classification; the existing Accounting Web manual file-upload window must become a first-class `MANUAL_UPLOAD` acquisition path through that same Inbox/parser/review pipeline, while provider API remains the third acquisition source. No source, Prisma schema/migration, scanner allowance, dependency manifest, provider-wire behavior or baseline count changes in this planning batch; Accounting/Reporting/Analytics remains Foundation **3**, External **1**, Identity **2**, Runtime **7**, total **13**, with `legacyPublicCycleComponents=[]`.

2026-09-12 Phase 9 Slice 5A readiness is **COMPLETE** and Slice 5B is **MERGED / CI GREEN / DEPLOYED / RUNTIME SMOKE VERIFIED** through PR #2288, final head `c2d01b89`, CI #5516 and squash merge `cbe8ad6f`. The target remains an Accounting-owned double-entry Journal + Chart-of-Accounts core only; current Expense/Revenue/statement/report/Web paths remain on their existing contracts until later slices. Current Accounting-owned records are explicitly disposable and require no historical compatibility/backfill solely for preservation. Clover evidence refines 5C: monthly processing statements are settlement evidence, while the daily Closeout arrives as structured **email body** content and is batch-control reconciliation evidence only. The merged journal introduced no new cross-context import, scanner allowance or public cycle, so Accounting/Reporting/Analytics remains Foundation **3**, External **1**, Identity **2**, Runtime **7**, total **13**. The 5B migration was applied on the running VM on 2026-09-12 and the user reported normal deployment/runtime smoke behavior.

2026-09-12 Phase 9 Slice 5C readiness is **MERGED / NO GRAPH CHANGE** through PR #2290 / squash merge `7419c982`; 5C-A Unified Inbox Core is **MERGED / CI GREEN** through PR #2291 / squash merge `913e88aa` after CI #5526; 5C-B Acquisition Cutover is **MERGED / CI GREEN** through PR #2292 / squash merge `6f1093a8` after CI #5530; and 5C-C Provider Financial Parsing + History is **MERGED / CI GREEN** through PR #2293 / squash merge `ce399a37`, final head `592bfdc0`, after CI #5535. 5C-A adds Accounting-owned SourceArtifact / ParseRun / InboxItem / TrustedSender / ProviderFinancialDocument / ProviderFinancialLine / provider-coverage persistence and an additive migration without Journal posting. 5C-B cuts Gmail body/attachments and current Web manual upload onto Unified Inbox, directly contracts the old receipt-upload route under explicit user authorization, and CI confirms the monotonic baseline Runtime **6**, Foundation **2**, External **1**, Identity **2**, total **11**, with no public SCC. 5C-C adds deterministic observed-format parsers for Clover Closeout/monthly, Uber monthly and Fantuan monthly evidence; provider financial evidence before **2026-06-01** is recognized but not materialized; Uber READY artifacts are accessed only through the existing External Channels public reporting boundary; Accounting automation requests only `PAYMENT_DETAILS_REPORT` + `FINANCE_SUMMARY_REPORT`; `ORDERS_AND_ITEMS_REPORT` is excluded; and unknown Uber API CSV schemas remain provider-parser-pending instead of being guessed. No new Prisma/schema/migration or dependency direction was introduced by 5C-C. The existing UI `accountingStartDate` is the future POS/Web financial-statistics lower bound and will be set to **2026-06-01**. The 5C-A migration has not yet been applied on the running VM.

2026-09-12 Phase 9 Slice 5D readiness is **COMPLETE / NO GRAPH CHANGE** at `origin/dev@8cacdf60`. The audit confirms the 5B Journal writer is ready for canonical fact consumption, but the provisional `Order.totalCents` revenue path cannot be promoted as-is. Production read-only evidence shows historical PaymentTransaction coverage is absent, Store Balance top-up/use is real, most existing OrderAmendment rows lack authoritative occurrence timestamps, and WECHAT_ALIPAY required an explicit Accounting funds-flow policy. The later user decision resolves WECHAT_ALIPAY as Cash and also fixes Points as Sales Discount, Daily Special as nominal Revenue + separate discount, Store Balance as liability, and undated legacy refunds/amendments as 5D-C exceptions. The current merged Accounting / Reporting / Analytics baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with `legacyPublicCycleComponents=[]`.

2026-09-12 Phase 9 Slice 5D-A is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2296 / squash merge `7f35878f`; final head `ffa49ad6` passed CI #5545. Orders, Loyalty and Payments each expose a dedicated token-backed V1 financial-fact reader/module through their owner public surface; Accounting is deliberately not wired as a consumer in this slice, so no new cross-context runtime direction or scanner allowance is added. Orders additionally freezes new paid Orders into a separate append-only `orders.financial / order.financial_sale.v1` `OpsEvent` in the same create/finalize transaction across Web/POS, Unified Payment and external ingestion. This is intentionally distinct from `order.accepted`; the reader prefers immutable SALE snapshots and marks pre-cutover rows `LEGACY_CURRENT_ORDER`, preventing a later mutable row from rewriting the new immutable source fact. Loyalty exposes stable Store Balance principal movements without leaking ledger UUIDs; Payments exposes only final SUCCEEDED money facts and stable checkout business identity, not concrete Clover infrastructure or PaymentTransaction DB identity. No Prisma/schema/migration, Journal posting, package dependency or production Web Clover behavior changes are included. CI #5545 confirmed the merged Accounting / Reporting / Analytics baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with `legacyPublicCycleComponents=[]`.

2026-09-12 Phase 9 Slice 5D-B0 is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2297 / squash merge `124cd76c`; final head `064e098e` passed CI #5549. After the user removed finance-affecting test Orders/accounts, the read-only historical baseline is 1215 financial-status Orders since 2026-06-01 Toronto midnight, zero Store Balance opening/post-cutover principal activity, zero PaymentTransaction and zero AccountingJournalEntry. Five mutable legacy SALE rows are owner-classified as non-replayable from current Order state (3 `SWAP_ITEM`, 2 ordinary `RETENDER`); reversal-only records remain separate 5D-C facts and do not erase the original SALE. Of 129 legacy Daily-Special Orders lacking immutable nominal-price evidence, the final conservative owner-side current-Catalog policy classifies **28** as `CATALOG_STABLE_MATCH` and **101** as `MANUAL_OVERRIDE`: 62 old generic Roujiamo rows fail identity compatibility, while all 39 Liangpi rows are held for manual reconstruction because compatible historical evidence reaches an $8.99 effective Daily-Special base while current Catalog base is $7.49, disproving price stability for that identity/history. This does not add a new Orders -> Catalog direction: Orders already consumes `CATALOG_ORDER_FACTS_READER`, and B0 reuses that public capability while preventing Accounting from reading Catalog or OrderAmendment internals. CI #5549 confirms Accounting remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with public SCC empty. The same slice corrects `accountingStartDate` to Store-local midnight and adds a canonical-posting fail-closed requirement when the setting is absent. No Prisma/schema/migration, Journal posting, compatibility path or provider behavior is added.

2026-09-12 Phase 9 Slice 5D-B1A is **DEPLOYED / DB VERIFIED / NO GRAPH CHANGE** through PR #2299 / squash merge `d74b2563`; final head `b4a1e0ec` passed CI #5553. The additive migration completed in production at `2026-09-13T01:54:09Z`; post-deploy read-only verification shows 21 Accounting accounts, the new active CAD `account_store_balance_liability` classified LIABILITY, and 0 Journal entries/lines. No opening Journal or historical backfill was created. CI #5553 confirmed Accounting remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-12 Phase 9 Slice 5D-B1B is **MERGED / CI GREEN** through PR #2304 / squash merge `5b35517a`; final head `551cd772` passed CI #5571. Accounting adds an internal canonical SALE mapper/posting service that consumes replay-qualified Orders facts plus Loyalty Store Balance principal only through owner `public-api` modules, then delegates the atomic Journal/Audit mutation to the existing Accounting Journal writer. The deterministic mapping covers Cash/WECHAT_ALIPAY, Clover pending, Uber pending, Store Balance liability, Sales Discounts, gross Sales Revenue, delivery, HST and card surcharge; preview blocks post-sale mutations, manual/unresolved historical pricing, pre-start-date facts and invariant failures. Payments is intentionally not required because historical PaymentTransaction coverage remains zero; it stays a later parity/reversal source. B1B introduces an intentional public Accounting -> Orders capability edge and reuses the existing public Identity/Loyalty direction, but does not increase direct-import debt; CI #5571 confirmed the direct baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with public SCC empty. The service is not exposed via AccountingController/scheduler, so no second active revenue write path, dual-write or historical backfill is activated in this slice.

2026-09-12 Phase 9 Slice 5D-B2A is **MERGED / CI GREEN** through PR #2306 / squash merge `d769672e`; final head `2926b964` passed CI #5576. Production read-only evidence confirms `accountingStartDate=2026-06-01`, Store timezone `America/Toronto`, and both Journal and provisional AccountingTransaction counts still zero before replay. B2A adds a read-only Accounting-owned canonical SALE range preview plus a narrow Loyalty batch fact read on the existing public boundary; it reuses the B1B policy, reports deterministic plan hash, READY/BLOCKED exception inventory, amount parity and aggregate Journal debit/credit parity, and writes no Journal rows. The coexistence with `/accounting/automation/order-accrual` is registered as `accounting.order-revenue-journal-cutover.v1` shadow-only compatibility; the old path remains the sole Revenue writer until B2B first retires/demotes it and only then enables canonical replay. CI #5576 confirmed no new context direction or direct-import allowance, with baseline Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-13 Phase 9 Slice 5D-B2A.1 is **MERGED / CI GREEN / DEPLOYED / NO GRAPH CHANGE** through PR #2311 / squash merge `a68a9e53`; final head `e7a0c744` passed CI #5587. The user-approved historical Daily-Special reconstruction is constrained to an explicit manifest of the 105 reviewed `MANUAL_OVERRIDE` Order stable IDs and remains entirely inside the existing Orders-owned replay qualification boundary. Approved legacy rows use `MAX(current Catalog base, persisted historical effective base)` only to reconstruct nominal Daily-Special Revenue/discount presentation; historical option value remains persisted Order evidence, unlisted legacy rows keep the existing conservative `MANUAL_OVERRIDE` behavior, and immutable future SALE facts cannot enter this branch. No new public edge, direct import, scanner allowance, Prisma/schema/migration, Journal write or provider behavior is introduced; the recorded baseline therefore remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty. Production logs show two post-deploy preview HTTP 200 responses, and the user subsequently confirmed the actual preview body was reviewed and the expected 1210 replay-ready records parsed correctly. The exact fresh plan hash and runtime parity/balance/block checks remain enforced by B2B before the first write.

2026-09-13 Phase 9 Slice 5D-B2B is **PRODUCTION VERIFIED / CLOSED / NO GRAPH CHANGE** through PR #2313 / squash merge `72395609`; final head `6171aa96` passed CI #5595. The provisional `automation/order-accrual` controller route and `autoAccrueOrderRevenue()` implementation are removed before canonical Journal write authority is exposed. The Accounting-owned replay POST reuses the existing B2A owner-public reads and B1B Journal writer; it requires an exact recomputed `planHash`, zero amount delta, balanced draft totals, only `POST_SALE_MUTATION` blocks, exact stable-ID acknowledgement of that blocked inventory, and zero retired `AUTO_ORDER*` AccountingTransaction rows before writing. Production deployment verified the old endpoint unavailable (404) and the new replay route mapped; a fresh preview for `2026-06-01` through `2026-09-13` exclusive at `4750_Yonge_Street` produced plan `83f242b85a4f85b48db9803454ba9a14b023c2f574678806e03e71983c86c258`, 1215 candidates / 1210 READY / five mutation-only blocks, zero parity delta, and balanced debit/credit of 2,163,201 cents. The first replay persisted exactly 1210 Journal entries / 3864 lines / 1210 audit rows with 1210 distinct source facts and idempotency keys, zero mutation SALE rows and zero retired `AUTO_ORDER*` rows; a second same-plan replay left every count and amount unchanged, proving idempotent convergence. `accounting.order-revenue-journal-cutover.v1` is therefore closed. CI #5595 and production verification introduced no new cross-context import, public edge, scanner allowance, Prisma/schema/migration, provider behavior or dependency debt; the baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty. The five blocked mutations remain 5D-C scope.

2026-09-13 Phase 9 Slice 5D-C0A is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2317 / squash merge `311c2979`; final head `8bf87768` passed CI #5607. Orders now owns an immutable post-sale financial-fact capability (`order.financial_adjustment.v1` / `order.financial_reversal.v1`) backed only by Orders-owned `OpsEvent` persistence and exported through `ORDER_FINANCIAL_CHANGE_FACTS_READER`. The fact contract separates whole-Order tender before/after from the current change settlement declaration, requires a settlement method for non-zero tender movements, freezes redeemed-value returns separately, and preserves provider occurrence evidence for confirmed external cancellation. Accounting is deliberately not wired as a consumer in C0A, and Payments/Loyalty remain authoritative for actual money/liability reversal corroboration. CI introduced no new context direction, direct-import allowance, public SCC, Prisma/schema/migration, package dependency, Journal write or provider execution change; the baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty. Deployment/runtime verification is not claimed by this source merge.

2026-09-13 Phase 9 Slice 5D-C0B is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2319 / squash merge `fde52e19`; final head `701c18c0` passed CI #5612. Payments adds an owner-public `PAYMENT_REVERSAL_FINANCIAL_FACTS_READER` for managed REFUND/VOID transactions plus provider-webhook reversal deltas, while the existing `PAYMENT_FINANCIAL_FACTS_READER` resolves reversal Order/Store identity through the original provider-correlated SALE and its checkout binding. The durable `payment.reverse-sync.completed` event freezes provider occurrence time plus previous/current cumulative refunded base amount and per-event delta. Managed/webhook duplicate money facts, zero-delta webhook observations and over-refund aggregates fail closed or are suppressed. Accounting is deliberately not wired as a C0B consumer, and no new public direction, direct import, scanner allowance, Prisma/schema/migration, Journal write, Clover execution behavior or Web Ecommerce cutover is introduced; the recorded baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-14 Phase 9 Slice 5D-C1 readiness audit is **READY FOR FORWARD SHADOW PREVIEW / NOT READY FOR HISTORICAL RECONSTRUCTION OR JOURNAL POSTING**. The approved C1-A shape reuses the existing public Accounting -> Orders / Identity-Loyalty directions and intentionally adds Accounting consumption of the already-public Payments financial-fact capability; no owner internals, Prisma delegates or new persistence ownership are allowed. Matching is stable-ID based (`changeFactStableId` + `orderStableId` + owner fact IDs), CARD/Store Balance settlement requires Payments/Loyalty corroboration respectively, ambiguous provider matches remain blocked, webhook `null` refund components stay unknown, and the eight legacy exceptions remain outside automatic READY reconstruction. No Prisma/schema/migration is required by the audited design.

2026-09-14 Phase 9 Slice 5D-C1-A is **MERGED / CI GREEN / DEPLOYED / CASH + STORE BALANCE PRODUCTION VERIFIED / CARD STRICT-EVIDENCE NEGATIVE VERIFIED / PUBLIC EDGE ADDED WITH DIRECT BASELINE PRESERVED** through PR #2320 / squash merge `df70660f`; final head `91cde8c5` passed PR CI #5619 and merge SHA `df70660f` passed post-merge CI #5620. AccountingModule composes `OrderFinancialChangeFactsModule` and `PaymentFinancialFactsModule` through owner public surfaces, establishing the intended one-way Accounting -> Payments read capability alongside the existing Accounting -> Orders/Loyalty reads. Orders change facts add only a stable-Order batch operation on the already-existing public Accounting -> Orders edge, allowing whole-Order evidence matching before range filtering; Payments adds analogous stable-Order batch reads. `PaymentFinancialFactsModule` continues to alias the existing `PAYMENT_TRANSACTION_REPOSITORY` through `PaymentsModule`; CI #5614 proved that the attempted direct Prisma-backed composition would increase `payments-clover -> runtime-data-ci-ops` debt from **8 -> 9**, so that edge was removed rather than changing the baseline or adding an allowance. CI #5617 showed that the pre-existing Payments guard conflated any joint Orders+Payments import with execution orchestration. With explicit operator authorization, that guard is narrowed so execution coordination is still confined to Unified Payment orchestration, while the fixed Accounting canonical-change consumer set may combine only `orders/public-api` + `payments/public-api` for read-only financial reconciliation/shadow matching; the guard separately rejects owner deep imports, Payments execution/provider services and `createJournalEntry()` calls in that role. Production CASH verification confirmed missing-SALE-anchor blocking, subsequent READY adjustment/reversal drafting, zero unmatched Payment reversals, debit/credit parity **2936 / 2936 cents**, and deterministic plan/draft hashes across repeated reads. Production Accounting code still has no Orders/Payments/Loyalty deep import, and source review finds no reverse Payments/Orders/Loyalty -> Accounting import. The recorded direct-import baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, and public SCC remains empty. No Prisma/schema/migration, canonical-change Journal write, provider execution path, Web Ecommerce cutover or compatibility allowance is added.

2026-09-14 Phase 9 Store Balance SALE tender semantic hotfix is **MERGED / CI GREEN / DEPLOYED / PRODUCTION VERIFIED / NO GRAPH CHANGE** through PR #2322 / squash merge `3697e6e1`; feature head `b40970a2` passed PR CI #5625 and merge SHA `3697e6e1` passed post-merge CI #5626. Production verification exposed that the Accounting B1B SALE mapper interpreted owner `paymentTotalCents` as external tender even though the Orders public contract defines it as the payable total after card surcharge. The fix remains wholly inside Accounting: it validates `paymentTotalCents = orderTotalCents + cardSurchargeCents` and derives external tender by subtracting Loyalty-owned Store Balance redeemed principal. Post-deploy verification confirmed the `$8.46` Store Balance SALE created a balanced **946 / 946** canonical SALE Journal and its full-refund C1-A candidate became READY; the combined CASH/Store-Balance shadow reached **3 READY / 0 BLOCKED / 3882 = 3882**. Orders/Loyalty public contracts, persistence ownership, Accounting -> Orders/Loyalty/Payments directions, scanner allowances and compatibility state are unchanged. The direct-import baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with public SCC empty.

2026-09-14 Phase 9 C1-A.1 governance remains the existing `payments.pos-card-legacy.v1` compatibility with **NO GRAPH CHANGE**. Accounting does not gain a POS rollout-policy dependency: legacy in-store CARD changes use explicitly labeled Orders-declared settlement authority, while Unified/Terminal CARD stays strict on Payments reversal evidence. Historical interpretation comes from immutable owner facts rather than a wall-clock cutover. The separate Phase 9 closeout data-hygiene gate still requires deliberately created test fixtures and their dependent Order/change/payment/Loyalty/Accounting artifacts to be inventoried and resolved before the authoritative final closeout snapshot.

2026-09-14 Phase 9 C1-A.1 implementation is **MERGED / CI GREEN / DEPLOYED / PRODUCTION VERIFIED / NO GRAPH CHANGE** through PR #2325 / final head `7e4ae569d153f95172535d1122a5ef7d010d6f5f` / squash merge `35ece2dafbbcd0e49685821690208544d4d1aee8`; PR CI #5635 and post-merge CI #5636 passed. Orders added only the additive immutable `posCardExecutionEvidence` owner-fact field, and Accounting continues to consume the same Orders + Payments public financial-fact surfaces introduced in C1-A. Production verification returned **4 READY / 0 BLOCKED / 4728 = 4728**, preserved the prior CASH + Store Balance **3882 = 3882**, and made the existing legacy CARD full reversal READY at **846 = 846** under `LEGACY_ORDER_DECLARED` with zero Payment facts/reversal facts; read-only DB checks also remained zero for Payment checkout/transaction evidence and canonical-change Journals/Audits. No Accounting -> POS edge, direct-import allowance, SCC/cycle, Prisma/schema/migration or rollout-config dependency was introduced. The recorded baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-14 Phase 9 Slice 5D-C1-B is **MERGED / CI GREEN / DEPLOYED / PRODUCTION VERIFIED / NO GRAPH CHANGE** through PR #2327 / final head `dda6e7453144802c1472dd9995cd3a7183c4f1f0` / squash merge `939d71255b232a11a4b580ac76275c267f6a2bdc`; PR CI #5642 and post-merge CI #5643 passed. The C1-A shadow reader remains the sole Orders/Payments/Loyalty reconciliation reader; the Accounting-local execution service consumes only that Accounting-owned shadow plan and the existing Accounting Journal service, so it creates no additional owner-context import direction. Production verification used fresh plan hash `91a1e9220a7d6324df86a2aaf80e9f58b492ddedecb739888c7a79e2e0f6b3ca`, posted exactly four canonical change Journals / thirteen lines / four CREATE Audits at balanced **4728 / 4728** cents, and an identical retry left all counts unchanged. The legacy CARD reversal retained explicit `LEGACY_ORDER_DECLARED` authority without fabricated Payments reversal evidence. No owner deep import, scanner allowance, reverse dependency, Prisma/schema/migration, legacy `AccountingTransaction` writer or production Web Clover path was added. CI confirmed the recorded baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, with public SCC empty.

2026-09-14 Phase 9 Slice 5D-C2 is **PRODUCTION VERIFIED / PASS WITH ONE DOCUMENTED UNRESOLVED EXCEPTION / NO GRAPH CHANGE**. The operator approved an exact-stable-ID one-time historical reconstruction for seven of the eight pre-C0A exceptions: five post-sale mutation Orders were materialized as Orders-owned netted-final-state `order.financial_sale.v1` OpsEvents, and two historical CARD full refunds were materialized as Orders-owned `order.financial_reversal.v1` OpsEvents after direct Clover Dashboard verification. The repair did not add a runtime fallback, Payments evidence, owner deep import, public-contract edge, scanner allowance, Prisma/schema/migration, compatibility token or direct Accounting ledger write; Accounting consumed the seven facts only through the existing guarded SALE/change replay boundaries. Production replay added exactly **7 JournalEntries / 21 JournalLines / 7 CREATE Audits** on top of the C1-B baseline, ending at **1228 / 3921 / 1228** with legacy `AUTO_ORDER* = 0`. `cmsrqiohb000ons01ppnwp759` remains deliberately unresolved because its Orders FULL_REFUND state could not be corroborated by a Clover refund, and no reversal OpsEvent/Journal was created. Dependency ownership therefore remains unchanged: Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-14 Phase 9 Slice 6A is **SOURCE IMPLEMENTED / LOCAL REVIEW GATE / NO GRAPH DIRECTION CHANGE EXPECTED** on branch `phase9-slice6a-uber-reporting-identity-boundary`. The existing Accounting -> External Channels reporting edge is narrowed: `UberEatsReportingPort.requestFinancialReports()` no longer exposes provider `storeUuids`; Accounting submits only business dates and allowed report types, while External Channels owns `eats.report` entitlement evaluation plus provisioned `UberStoreMapping` resolution and provider UUID normalization. Accounting no longer reads `UBER_EATS_APP_SCOPES` or queries `uberStoreMapping` for reporting. The implementation reuses the existing Uber mapping repository/config providers and adds no new cross-context import direction, Prisma adapter, scanner allowance, schema/migration, compatibility path or package dependency. The recorded direct baseline is therefore intended to remain Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty; authoritative scanner/CI confirmation is deferred until user review and GitHub Actions.

2026-09-15 Phase 9 Accounting Inbox structured expense CSV fallback is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2341 / final head `156854c4` / squash merge `9c358405`; PR CI #5692 and post-merge CI #5693 passed. This revises the old 5C-B transport assumption without moving ownership: manual/Gmail CSV still enters the Accounting-owned Inbox and first evaluates the existing Accounting provider-recognition capability; only an unambiguous provider miss can enter an Accounting-local structured-expense parser. Provider API CSV stays on the existing provider-owned financial path. The new parser is generic (semantic date/amount headers plus stronger bill/invoice evidence or vendor/description context), fail-closed for ambiguous/bare/malformed schemas, and introduces no cross-context import. Single-row structured expense evidence may seed the existing editable Expense suggestion; multi-row or partially invalid CSV is recorded only as a batch candidate and is blocked from the one-artifact/one-expense confirmation path. No schema/migration, package dependency, scanner allowance, public edge, Journal authority or financial-posting policy changes; the recorded direct-import baseline remains Foundation **2**, External **1**, Identity **2**, Runtime **6**, total **11**, public SCC empty.

2026-09-15 Phase 9 Accounting image OCR + post-confirm binary retention is **MERGED / CI GREEN / DEPLOYED / FUNCTIONAL VERIFICATION IN PROGRESS** through PR #2342 / final head `f90f513a` / squash merge `a4c418f2`; PR CI #5699 passed, and the follow-up user-generated migration `20260916002149_add_accounting_image_binary_retention` reached `dev@3608c2e2` with CI #5701 green before production deployment. OCR and retention stay wholly inside Accounting: original bytes are the OCR source; post-confirm compression is a separately audited image-storage lifecycle using the existing Sharp/Tesseract stack. A dedicated TransactionClient-only retention writer owns the Accounting-internal persistence while orchestration reaches it through the existing `AccountingOperationsService`; there is no new context import or `PrismaService` boundary. Confirmed image Expense attachments use an Accounting-local stable artifact-content URL so derivative acceptance never rewrites posted Transaction/Expense URLs. The persistent image-optimization queue covers `ORIGINAL_PRESENT`, `CANDIDATE_READY`, and `PURGE_PENDING`, allowing browser refresh/reopen recovery without adding another ownership edge. Initial PR CI correctly rejected a third direct Accounting -> architecture-foundation upload-path import; the final fix centralized acquisition/controller/retention storage-root access behind one Accounting-local adapter and tightened that pair from **2 -> 1** rather than widening the scanner allowance. CI confirmed Foundation **1**, External **1**, Identity **2**, Runtime **6**, total **10**, public SCC empty. The migration is now merged and deployed; no package dependency, external/public context edge, provider wire contract, Journal authority or posting-policy change was introduced.

2026-09-15 Phase 9 manual Upload library + evidence-state permissions is **MERGED / CI GREEN / NO GRAPH CHANGE** through PR #2344 / final head `00cf803a` / squash merge `376cea32`; PR CI #5709 passed. The change stays wholly inside the existing Accounting/Web boundary: an Accounting-owned `Prisma.TransactionClient` writer owns permanent deletion of eligible never-confirmed `MANUAL_UPLOAD` evidence, while the existing acquisition service owns physical-file cleanup. The Upload library is an Accounting-local read model; Gmail/Provider API evidence and confirmed/provider-financial/transaction-backed evidence remain protected. Manual Duplicate registration stores `storedUrl = null` atomically in the existing SourceArtifact registration transaction and acquisition removes the just-written redundant raw file, so duplicate metadata remains visible without a second retained binary. CI confirmed no new public/deep context import, Prisma schema/migration, package dependency, scanner allowance, Journal authority or posting-policy change; the direct-import baseline remains Foundation **1**, External **1**, Identity **2**, Runtime **6**, total **10**, public SCC empty.

2026-09-15 Phase 9 Accounting manual-upload filename encoding hardening is **MERGED / CI GREEN / DEPLOYED / PRODUCTION VERIFIED / NO GRAPH CHANGE** through PR #2346 / final head `ff804de9` / squash merge `03efff85`; PR CI #5717 passed. Production read-only evidence had confirmed browser UTF-8 filenames were being interpreted as Latin-1 at the Multer multipart `originalname` boundary (`三秦肉夹馍` -> `ä¸ç§¦èå¤¹é¦`). The fix remains Accounting-local: new `MANUAL_UPLOAD` filenames are conservatively normalized before detection/persistence/parser recognition; historical mojibake test rows are intentionally outside compatibility scope and may be permanently deleted through the Upload library; Gmail/Provider API filename semantics are unchanged. On 2026-09-16 America/Toronto, the operator confirmed the production filename defect is resolved for new manual uploads. No schema/migration, package dependency, context edge, scanner allowance, Journal authority or posting-policy change was introduced; CI preserved Foundation **1**, External **1**, Identity **2**, Runtime **6**, total **10**, public SCC empty.

2026-09-16 Phase 9 Accounting Inbox receipt-image OCR quality hardening is **MERGED / CI GREEN / DEPLOYED / QUALITY GATE VERIFIED / OCR RECOGNITION STILL FAILED / NO GRAPH CHANGE** through PR #2349 / final head `eb784b99` / squash merge `74c484fa`; CI #5729 passed. The change remains wholly inside Accounting and reuses the existing Accounting receipt-image policy plus Sharp/Tesseract infrastructure: original SourceArtifact bytes remain the only OCR source; a bounded analysis preview drives generic geometry-based receipt-width estimation and adaptive ordered vertical segmentation so longer receipts add OCR regions rather than being globally squeezed, while receipt contrast/binary strategies, deterministic quality scoring and a bounded mixed-language fallback replace the prior single `eng+chi_sim / --psm 6` pass. Segmented text is merged in source order with deterministic overlap-line deduplication, and receipts beyond the explicit region budget fail closed instead of silently reducing text scale. Production re-upload confirmed that the new quality gate rejects low-quality OCR instead of materializing garbage, but the same real receipt still failed recognition at score `265`. No image-retention writer/query, PDF/CSV/provider parser, public API, Prisma schema/migration, package/system dependency, scanner allowance, Journal authority or financial-posting policy changes were introduced. CI confirmed Foundation **1**, External **1**, Identity **2**, Runtime **6**, total **10**, public SCC empty.

2026-09-16 Phase 9 Accounting Inbox real-receipt OCR follow-up is **SOURCE IMPLEMENTED / REMOTE SUBMISSION IN PROGRESS / NO GRAPH CHANGE EXPECTED** on `phase9-accounting-image-ocr-real-receipt`. The same Accounting-local OCR boundary now uses its <=1000px grayscale analysis preview to accept only a high-confidence light-paper horizontal band before vertical segmentation, with full-width fallback when uncertain; the second English receipt strategy uses a bounded sliding-window local-mean threshold instead of a fixed global threshold. OCR normalization/scoring and parse-error diagnostics are tightened without widening any runtime ownership edge. No image-retention lifecycle, PDF/CSV/provider parser, Prisma schema/migration, package/system dependency, public API, scanner allowance, Journal authority or financial-posting policy change is introduced. Expected direct-import baseline remains Foundation **1**, External **1**, Identity **2**, Runtime **6**, total **10**, public SCC empty pending GitHub Actions after user review.

2026-09-16 Phase 9 Expense Inbox ownership + CAD functional-currency hardening is **MERGED / PR CI GREEN / POST-MERGE CI GREEN / NO GRAPH CHANGE** through PR #2359 / final head `db0fe8ba` / squash merge `f77b66d0`; PR CI #5763 and post-merge CI #5764 passed. Accounting Inbox now owns evidence-backed Expense review through category aggregation and confirmation; the temporary product-item calculator moves from Expenses into the Inbox UI and still persists only category totals. Expense confirmation collapses the former two-step pending-materialization path into one Accounting-owned Serializable transaction that creates the confirmed ExpenseDocument, CAD category Transactions/Audits and confirmed materialization link atomically while keeping Inbox mutation inside the designated writer boundary. Source-document currency/amount stays recognition evidence while booked Expense/Transaction money is explicitly CAD and non-CAD payment accounts fail closed. The operator subsequently executed the reviewed legacy-data cleanup; read-only verification confirms the seven old Gmail pending ExpenseDocuments and old random-ID CIBC account are gone while canonical `account_primary_bank` remains valid. No Prisma schema/migration, dependency manifest, Textract runtime, context import, scanner allowance, Journal authority, provider settlement or revenue-posting policy changes; CI preserved Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty.

2026-09-16 Phase 9 Textract Expense Recognition Provider is **MERGED / PR CI GREEN / POST-MERGE CI GREEN / DEPLOYED / REAL RECEIPT + DATE-ARBITRATION VERIFIED / LINE-ITEM-HINT FOLLOW-UP LOCAL / NO GRAPH CHANGE** through PR #2360 / final head `cea260e0` / squash merge `8cd2168f`, followed by date hardening PR #2362 / final head `25b64577` / squash merge `93322a61`; PR/post-merge CI #5767/#5768 and #5775/#5776 passed. AWS Textract `AnalyzeExpense` remains behind the Accounting-local recognition boundary and opt-in `ACCOUNTING_TEXTRACT_ENABLED`. Images use a transient auto-oriented/high-confidence receipt-cropped bounded JPEG for Textract and fall back to existing Tesseract on provider/preparation failure; the immutable SourceArtifact and post-confirm image-retention lifecycle are unchanged. Native-text PDFs stay on local Poppler/provider parsing; only empty-text scanned PDFs may try the synchronous Textract fallback, with no S3/SNS/SQS/async-job path. Production re-upload of the known Foody `$42.38` receipt confirmed `AWS_TEXTRACT`, applied crop `624x1920`, matched subtotal/tax/total and all three line-item prices, while the provider's incorrect USD suggestion remained non-canonical (`sourceCurrency = null`). The date follow-up is now deployed/verified: despite provider candidates normalizing to both `2026-09-01` and `2026-09-08`, the latest ParseRun correctly leaves `date = null` for Inbox review. The authorized `phase9-textract-line-item-hints` follow-up stays inside Accounting/Web and adds only a bounded ParseRun review projection plus additive browser consumption: at most 50 description/price/confidence hints, Textract-backed generic parser v3 (other generic paths remain v2), auto-prefill only for complete reconciled hint sets, and a CAD source-currency gate before recognized source amounts may aggregate into CAD categories. These hints remain non-canonical review evidence and never become SKU/Expense/Journal rows. No package, Prisma schema/migration, context import, scanner allowance, Journal authority or posting-policy change is introduced. Direct-import baseline remains Foundation **1** / External **1** / Identity **2** / Runtime **6**, total **10**, public SCC empty.

2026-09-07 Phase 6 Slice 1 merged through PR #2231 / `1ad42319` after final head `f3550efd` passed PR CI #5318. It contracts three Payments/Clover -> Commerce deep imports by moving POS refund and reverse-sync orchestration onto the existing Orders public `POS_ORDER_OPERATIONS` capability. The monotonic pair baseline is therefore `payments-clover -> commerce-orders-fulfillment 8 -> 5`, and current Payments/Clover total outgoing direct debt is **54**. Public SCC remains empty. The Phase 6 readiness baseline refresh merged through PR #2232 / `94cff60f` after final head `f35bcd5f` passed CI #5321.

Phase 6 Slice 1B merged through PR #2233 / `be21c8c5` after final head `0a2a01d8` passed CI #5326. `PreparedPaymentOrderSnapshot` is normalized to V2 before public port contraction: persisted preparation removes internal `User.id`, `Coupon.id`, `OrderItem.id` and `UserCoupon.id`, makes `storeStableId` explicit, and preserves assigned-coupon selection as a non-identity boolean while Benefits resolves its own records through stable identities. Unified-payment idempotency hashing also excludes internal `selectedUserCouponId` and `checkoutIntentId`, retaining only stable order facts plus the assigned-coupon business intent. V1 read compatibility is intentionally not retained for the coordinated non-business-hours cutover; the production `PaymentCheckoutAttempt` table was re-audited at **0 rows** before implementation. Slice 1B itself leaves `payments-clover -> commerce-orders-fulfillment` at **5** and Payments/Clover total at **54**.

Phase 6 Slice 1C merged through PR #2234 / `bf95051f` after final head `a042ea10` passed CI #5329. Orders now exposes the unchanged V2 preparation contract through `PAYMENT_ORDER_PREPARATION`, backed by `OrdersService` via `useExisting`, and `PaymentCheckoutAttemptService` consumes that public port instead of deep-importing `orders.service`. This removes exactly one production direct import: the monotonic baseline contracts `payments-clover -> commerce-orders-fulfillment` **5 -> 4**, Payments/Clover total outgoing direct debt **54 -> 53**, and public SCC remains empty. Confirmed-payment finalization, OrdersModule composition imports and the production Web Clover legacy controller remain intentionally outside this slice.

Phase 6 Slice 2A merged through PR #2235 / `b1051c24` after final head `6169d4dd` passed CI #5332. POS now exposes payment-status and reverse-sync realtime delivery through `POS_PAYMENT_REALTIME`, backed by the existing `PosGateway` via `useExisting`, and the two Payment orchestration services consume that public capability instead of deep-importing `pos.gateway`. This removed exactly two production direct imports: `payments-clover -> store-operations-pos-print` **11 -> 9**, Payments/Clover total outgoing direct debt **53 -> 51**, and CI confirmed the architecture baseline with public SCC empty. Socket.IO event names/payloads, Payment truth, POS feature/config/guard/full-refund transport, module composition and Web Clover remain unchanged.

Phase 6 Slice 2B merged through PR #2236 / `e2d72e17` after final head `db442930` passed CI #5335. The three Payment/POS controllers consume the existing `PosDeviceGuard` through `pos/public-api.ts`, and the Unified Payment Core composition module imports the existing `PosDeviceModule` from that owner public surface. The initial barrel attempt failed API tests because eager `PosModule` loading created broad runtime circular initialization; the final design therefore retains the direct `PosModule` Nest composition import as legal wiring. The monotonic baseline contracts `payments-clover -> store-operations-pos-print` **9 -> 5**, reducing Payments/Clover total outgoing direct debt **51 -> 47**, and CI confirmed public SCC remained empty.

Phase 6 Slice 2C merged through PR #2237 / `51dd19ec` after final head `e76c5087` passed PR CI #5338. POS exposes legacy/manual full-refund management through `POS_FULL_REFUND_MANAGEMENT`, backed by the existing `PosOrdersService` via `useExisting`, while the Payment orchestration service and full-refund controller consume only the POS public token/port/input instead of `pos-orders.service`. POS keeps Web external-payment gating, Uber/manual-flow exclusion, amendable-status policy, operator/reason validation and audit decoration; managed Clover success/uncertainty/failure semantics remain unchanged. The monotonic baseline contracts `payments-clover -> store-operations-pos-print` **5 -> 2**, reducing Payments/Clover total outgoing direct debt **47 -> 44**; CI confirmed the baseline and public SCC remained empty. The remaining two production direct imports are the explicitly retained `PosModule` Nest composition edge and `PosCardPaymentFeatureConfig`.

Phase 6 Slice 2D merged through PR #2238 / `37f3e939` after final head `5e35bd7f` passed CI #5340. It is a docs-only ownership/cutover decision and therefore makes **no graph or baseline change**: `payments-clover -> store-operations-pos-print` remains **2** and Payments/Clover total remains **44**. `PosCardPaymentFeatureConfig` is classified as temporary `payments.pos-card-legacy.v1` compatibility, not as a lasting POS public policy or Payments capability. It is removed together with the legacy direct-paid CARD path and route-choice branches after POS ↔ Clover Terminal realtime synchronization/recovery, real-device acceptance, settlement proof, production stability and zero legacy invocation satisfy the registered cutover gate. The direct `PosModule` import remains legal Nest composition.

Phase 6 Slice 3A merged through PR #2239 / `239d8f74` after final head `782da646` passed CI #5343. It is an identity/persistence normalization and intentionally makes **no graph or baseline change**: `payments-clover -> commerce-orders-fulfillment` remains **4** and Payments/Clover total remains **44**. `PaymentCheckoutAttempt.plannedOrderId/orderId` and confirmed-payment `internalOrderId` plumbing are removed so Payments/orchestration no longer generate or persist Orders-owned UUIDs; Orders generates `Order.id` inside the existing atomic finalization transaction and only `orderStableId` remains across the checkout/recovery boundary. POS managed refund also stops propagating Order UUID into Payments. `PaymentTransaction.orderId` remains nullable and unchanged for a separate stable-reference decision before Web Unified Payment migration.

2026-09-08 Phase 6 Slice 3B merged through PR #2240 / `893fde49` after final head `6eb4b38c` passed CI #5346. It contracts the remaining confirmed-payment business import without changing the finalization transaction. Orders exposes `PAYMENT_ORDER_FINALIZATION`, backed by the existing `OrdersService` via `useExisting`; the public result contains only `orderStableId`, `orderNumber` and `pickupCode`, while the transaction continues to own Order creation, Benefits/Coupon COMMIT and durable `order.accepted`. `PosCardPaymentOrchestrationService` consumes the public finalization port and reuses `POS_ORDER_OPERATIONS.getByStableIdForStore()` for completed-checkout recovery instead of importing `OrdersService`. The monotonic baseline contracts `payments-clover -> commerce-orders-fulfillment` **4 -> 3**, reducing Payments/Clover total direct debt **44 -> 43**; CI confirmed the architecture baseline and public SCC remained empty.

2026-09-08 Phase 6 Slice 4A merged through PR #2241 / `00768897` after final head `d38dce42` passed PR CI #5348. The two remaining `OrdersModule` composition imports in `clover-web-checkout-orchestration.module.ts` and `pos-card-payment-orchestration.module.ts` consume the already-existing Orders public surface instead of `orders/orders.module`. This does not remove the Payments -> Orders dependency; it reclassifies exactly two implementation-path imports as approved public composition traffic while preserving the same Nest module class and wiring. The monotonic baseline contracts `payments-clover -> commerce-orders-fulfillment` **3 -> 1**, reducing Payments/Clover total direct debt **43 -> 41**. The sole remaining direct Payments -> Orders edge is the protected production Web `clover-pay.controller.ts -> OrdersService` seam. CI confirmed the architecture baseline and public SCC remained empty.

2026-09-08 Phase 6 Slice 4B merged through PR #2243 / `aa765f9d`; merged-dev CI #5354 passed API and Web. It intentionally makes **no graph/baseline change**. `CloverPlatformPaymentsGateway` plus its Platform v3 canonical HTTP/raw mapping moved from `clover-payment-provider.adapter.ts` into `payments/infrastructure/clover/platform/clover-platform-payments.gateway.ts`; `PaymentsModule` also stops exporting the internally consumed `PAYMENT_PROVIDER` and `CreatePaymentAttemptUseCase`. These are intra-context ownership/export contractions: `payments-clover -> commerce-orders-fulfillment` remains **1**, Payments/Clover total direct debt remains **41**, and no new public SCC/context edge is introduced. Architecture guards keep Platform concrete infrastructure unavailable to orchestration/POS/Orders and prevent Platform HTTP/raw mapping from returning to the adapter.

2026-09-08 Phase 6 Slice 4C merged through PR #2244 / `bc96c706` after final head `31efc862` passed PR CI #5358; merged-dev CI #5359 also passed API and Web. It intentionally makes **no graph/baseline change**. `CloverProviderConfig` and all in-context consumers separate the live Web Ecommerce compatibility configuration from Unified merchant/OAuth/Platform and Terminal device/REST Pay configuration. Missing Unified/Terminal variables fail closed with no fallback to the production Web merchant/token/base URL; production webhook ingress stays on the live Web merchant/auth scope. `payments-clover -> commerce-orders-fulfillment` remains **1**, Payments/Clover total direct debt remains **41**, and the public SCC/context graph is unchanged.

2026-09-08 Phase 6 Slice 4D merged through PR #2245 / `1cc4a829` after final head `c665b469` passed PR CI #5361; post-merge CI #5362 passed API and Web. It intentionally makes **no graph/baseline change**. Terminal REST Pay removes the temporary static OAuth-token configuration path and consumes the same `CLOVER_UNIFIED_MERCHANT_ID` database-backed `CloverMerchantAccessTokenService` lifecycle already used by Platform v3. The transport keeps its static device configuration internal, resolves Unified credentials only at request time, force-refreshes once on HTTP 401, and distinguishes pre-send credential unavailability from post-send network uncertainty. The deployed production SanQ runtime has since completed non-device Test Merchant OAuth/Platform verification, including `ACTIVE` store binding, canonical Platform v3 read, natural token refresh/rotation and post-restart encrypted-credential reuse; these runtime checks do not alter dependency counts. `payments-clover -> commerce-orders-fulfillment` remains **1**, Payments/Clover total direct debt remains **41**, and no new public SCC/context edge or scanner allowance is introduced. Device/Terminal financial verification remains pending a Clover Dev Kit.

2026-09-09 Phase 6 Web Clover cutover readiness audit is documentation/read-only governance only and makes **no graph/baseline change**. The protected Web `clover-pay.controller.ts -> OrdersService` compatibility seam remains the sole direct `payments-clover -> commerce-orders-fulfillment` implementation edge; the pair baseline therefore stays **1**, Payments/Clover total direct debt stays **41**, and public SCC remains empty. The audit classifies Platform v3 as the future canonical Web payment/refund truth but explicitly defers Web Unified Payment migration, production shadow reads, refund migration and legacy cleanup until Test App/device acceptance is complete and Unified authorization has moved from the Test Merchant to the operating production Clover merchant. No new scanner allowance is created for that deferral.

The 2026-09-09 Phase 6 source/architecture closeout likewise makes **no graph/baseline change**. It records that the bounded-context source objectives are complete at Payments/Clover direct debt **41** with public SCC empty, while the remaining Terminal and Web payment migrations continue under the two registered payment compatibility gates. Non-payment contexts may therefore become the next modularization owners without reclassifying protected payment seams as unfinished ordinary import debt.

2026-09-09 Phase 7 Slice 1 contracts the POS staff-auth implementation imports onto the already-existing Identity public surface. Four POS controllers now consume `SessionAuthGuard`, `RolesGuard`, and `Roles` through `auth/public-api.ts`; `PosModule` consumes `RolesGuard` publicly while intentionally retaining only the legal `PosModule -> AuthModule` Nest composition import. The monotonic baseline therefore contracts `store-operations-pos-print -> identity-customer-benefits` **14 -> 1**, reducing Store Operations / POS / Print total direct debt **29 -> 16**. PR #2250 final head `4b44debc` passed final PR CI #5374 after an initial Prettier-only architecture-spec lint failure in #5373, then squash-merged as `66f29561`. No route, guard ordering/role semantics, POS device credential behavior, Orders/Payments/Clover/Uber/printing behavior, Prisma/schema/migration, dependency or compatibility path changes. Public SCC remained empty; the retained direct Identity edge is the explicit AuthModule composition seam.

2026-09-09 Phase 7 Slice 2 contracts the remaining POS -> Brand/Store implementation imports behind a narrow Store-owned read capability. Brand/Store defines `STORE_STATUS_READER` / `StoreStatusReaderPort` with only the watchdog's schedule/temporary-close/timezone/close-time projection, binds it to the existing `StoreStatusService` through `useExisting`, and exports the token plus `StoreStatusModule` through `store/public-api.ts` without exposing the concrete service. `StoreStatusService` simultaneously stops importing its own public barrel and uses its internal config/schedule contracts directly, avoiding a public-api/module/service barrel cycle without `forwardRef` or wrapper wiring. POS injects the read port and imports the Store module only through the public surface. The monotonic direct allowance `store-operations-pos-print -> brand-store` is removed **2 -> 0**, reducing Store Operations / POS / Print total direct debt **16 -> 14**. PR #2251 final head `424d06fa` passed final PR CI #5378 and squash-merged as `8f78f0b5`; the architecture gate confirmed public SCC remained empty. No runtime store-status, watchdog, Uber pause/resume, Prisma/schema/migration, payment, printing, dependency or compatibility behavior changed.

2026-09-09 Phase 7 Slice 3 contracts only neutral API Foundation implementation-path usage. `common/public-api.ts` exposes `AppLogger`, `StableIdPipe`, and `ZodValidationPipe`; POS logger consumers and the POS Orders controller consume those utilities through the Foundation public surface, while `pos/public-api.ts` stops re-exporting the two Foundation-owned pipes. `common/pos-connectivity.ts` is intentionally not promoted into the Foundation public barrel because its heartbeat metadata/timeouts/status-resolution semantics are POS operational behavior also consumed by Uber order admission. The monotonic baseline therefore contracts `store-operations-pos-print -> architecture-foundation` **7 -> 2**, reducing Store Operations / POS / Print total direct debt **14 -> 9**. PR #2252 final head `fedeb9fe` passed final PR CI #5382 and squash-merged as `d3b7996b`. The two remaining Foundation edges explicitly preserve the unresolved POS-connectivity ownership signal; no route, validation behavior, provider protocol, Prisma/schema/migration, payment, printing, dependency or compatibility behavior is changed.

2026-09-09 Phase 7 Slice 4 is an ownership contraction with **no graph/baseline count change**. `PosConnectivityWatchdogService` stops reading Uber-owned `UberStoreMapping` persistence and no longer knows provider `uberStoreId`; it sends only SanQ `storeStableId` plus the existing ONLINE/PAUSED intent through the Uber public store-status capability. Uber's existing merchant application/persistence boundary resolves provisioned mappings internally via `findProvisionedMappingsByStoreStableId()` and reuses the existing provider-target sync path, preserving status payloads, idempotency, telemetry/alerts and fail-fast retry semantics. POS still reads POS-owned `PosDevice` heartbeat persistence directly, so `store-operations-pos-print -> runtime-data-ci-ops` remains **5**; the legal `PosModule -> UberEatsModule` composition edge keeps `store-operations-pos-print -> external-channels` at **1**. Phase 7 total direct debt therefore remains **9**, with public SCC empty after merge `af8b4d63`; PR #2253 final PR CI #5387 and resulting `dev` push CI #5388 both passed.

2026-09-09 Phase 7 Slice 5A is the **expand/shadow** half of the POS-connectivity persistence contraction and intentionally makes **no direct-import or public-SCC baseline change**. A POS-owned `PosConnectivityReadModel` purpose-built read fact is added in Prisma and maintained by `PosDeviceService`; Uber order admission reads it only for parity while the existing `PosDevice` + `common/pos-connectivity` calculation remains authoritative under registered compatibility `pos-connectivity.read-model-shadow.v1`. No `Uber -> POS public-api` dependency is added, preventing a reverse public edge while POS already consumes Uber public capabilities. PR #2254 squash-merged as `8abf3162`; exact PR-head CI #5393 and post-merge #5394/#5395 were green, the additive migration was deployed, and deliberate Uber Test Store/POS verification confirmed ONLINE shadow parity, OFFLINE -> provider Store unavailable, UNKNOWN projection when no heartbeat-capable ACTIVE POS exists, recovery to a fresh ONLINE lease, printer-server exclusion and zero projection/shadow failures. Therefore the configured Store Operations / POS / Print direct-debt baseline remains **9** (`architecture-foundation 2`, `external-channels 1`, `identity-customer-benefits 1`, `runtime-data-ci-ops 5`) and `legacyPublicCycleComponents` remains configured empty.

2026-09-09 Phase 7 Slice 5A.1 hardens the same shadow path before authority cutover and intentionally makes **no graph/baseline count change**. Heartbeat-capable authenticated activity advances the POS-owned projection monotonically; credential activity rechecks `status=ACTIVE` before recording `lastSeenAt`; the POS watchdog invokes the owner repair path during connectivity polling; and the rollout-era `UNKNOWN` fail-open safety is retired so both watchdog/provider availability and Uber admission treat “no active order-receiving POS” as unavailable while retaining the existing `POS_OFFLINE` provider reason-code contract. `common/pos-connectivity` and Uber's direct legacy `PosDevice` read deliberately remain until Slice 5B, so Store Operations direct debt stays **9** and no reverse `Uber -> POS` public/source edge is added. PR #2256 final head `873da579` passed exact PR CI #5401, squash-merged as `ee727ef2`, and post-merge CI #5402 passed. The merged state was deployed; production logs verified `pos_connectivity_unknown` at 16:43:17 followed by Uber store-status HTTP 200 / `SUCCEEDED`, repeated disabled-device heartbeat rejection with HTTP 401, recovery store-status HTTP 200 / `SUCCEEDED`, and `pos_connectivity_restored` / ONLINE at 16:46:18 with zero projection/shadow failure logs. The compatibility gate is therefore satisfied.

2026-09-09 Phase 7 Slice 5B completed the POS-connectivity ownership contraction through PR #2258. External Channels defines the required `UBER_POS_CONNECTIVITY_QUERY` / `UberPosConnectivityQueryPort`; the existing `UberOrderImportPrismaAdapter` is reused under both repository and connectivity-query tokens and reads only the POS-owned `PosConnectivityReadModel`. The optional mixed `getPosStoreConnectivity` repository method, configured-default-store guard, Uber direct `PosDevice` read, shadow compare/failure logging and Uber import of `common/pos-connectivity` were removed. The connectivity helper moved into `apps/api/src/pos`, contracting `store-operations-pos-print -> architecture-foundation` **2 -> 0** and `external-channels -> architecture-foundation` **11 -> 10**. Store Operations / POS / Print total direct debt contracted **9 -> 7** (`external-channels 1`, `identity-customer-benefits 1`, `runtime-data-ci-ops 5`), while `external-channels -> runtime-data-ci-ops` remained **24** because no second Prisma adapter was introduced. Final PR head `09ddc06c` passed CI #5408 and squash-merged as `d1c7d7b3`; the architecture baseline remained public-SCC free.

2026-09-09 Phase 8 Slice 8.1 via PR #2260 contracts only existing Auth/Foundation implementation paths onto already-established owner public surfaces. The four Uber access-decorator imports for `AdminMfaGuard`, `Roles`, `RolesGuard`, and `SessionAuthGuard` now consume `auth/public-api.ts`, reducing `external-channels -> identity-customer-benefits` **6 -> 2**. Six layer-legal `AppLogger` consumers in Uber API/infrastructure now consume `common/public-api.ts`, reducing `external-channels -> architecture-foundation` **10 -> 4**. The two application-layer `AppLogger` imports remain intentionally direct because the existing `UberTelemetryPort` is not behavior-equivalent for these merchant diagnostic logs: its structured workflow path filters current store context and `captureEvent()` would add persistence side effects. The remaining Foundation edges are those two application logger imports plus `getLogContext()` and `getUploadsAccountingDir()`; the remaining Identity edges are `SESSION_COOKIE_NAME` and the legal `AuthModule` composition seam. External outgoing direct debt therefore contracts **41 -> 31** while Runtime remains **24** and Orders remains **1**. PR #2260 final head `8efeb5e6` passed CI #5414, including the architecture baseline gate, confirming the public SCC remains empty, and squash-merged as `fc9bfc01`.

2026-09-09 Phase 8 Slice 8.2A contracts Store schedule semantic ownership without changing the dependency counter. The existing Uber application `UBER_BUSINESS_SCHEDULE_QUERY_PORT` is now composed at `ubereats.module.ts` from `UBER_STORE_CONFIG_QUERY` plus the Store public `STORE_SCHEDULE_READER`; all three direct Uber persistence `BusinessHour` accesses are removed, and the remaining schedule consumers resolve through that application port. The existing `store/public-api.ts` import already represented the legitimate `external-channels -> brand-store` public capability edge, so no new public edge or direct-import allowance is introduced. `external-channels -> runtime-data-ci-ops` remains **24**, Orders **1**, Identity **2**, Foundation **4**, and `tools/architecture/context-baseline.json` is intentionally unchanged. Focused architecture coverage rejects any production Uber persistence `.businessHour` access. PR #2261 final head `ce47baf1` passed CI #5418 and squash-merged as `87ebad20`; no local scanner/lint/build/test result was claimed.

2026-09-09 Phase 8 Slice 8.2B implements the authorized two-step Catalog/External dependency inversion on `dev@87ebad20`. `CatalogUberAvailabilityOrchestrationService` now depends on a Catalog-owned outbound availability-sync port; the concrete Uber binding remains only in the already excluded `catalog-uber-availability-orchestration.module.ts`, so the Catalog business-source -> External public edge is removed without changing synchronous best-effort runtime behavior. Catalog now owns a dedicated `CATALOG_EXTERNAL_MENU_FACTS_READER` public capability that maps canonical categories/items/modifier groups to stable IDs and ISO timestamps. `ubereats.module.ts` adapts that public reader to the Uber-owned `UBER_CATALOG_MENU_FACTS_QUERY` port for both API and dedicated worker composition, producing the intended one-way External -> Catalog canonical-read dependency while keeping `legacyPublicCycleComponents=[]`. Of the audited 17 Catalog Prisma delegate reads in Uber persistence, 15 are removed; the two deferred restore-source-price reads were transaction-sensitive only in the sense that they occurred inside the same callback as Uber writes, not because they used Serializable isolation or Catalog row locking. The deep-import counters remain Runtime **24**, Orders **1**, Identity **2**, Foundation **4**, so `tools/architecture/context-baseline.json` remains unchanged. PR #2262 final head `05291115` passed CI #5427 and squash-merged as `00561c82`.

2026-09-10 Phase 8 Slice 8.2B.3 closes the remaining Catalog semantic-read tail without changing the dependency counter. `UberMenuConfigImportPrismaAdapter.restoreItemPrice()` and `restoreOptionPrice()` now resolve source price/availability through the existing Uber-owned `UBER_CATALOG_MENU_FACTS_QUERY`, whose composition is backed by Catalog-owned `CATALOG_EXTERNAL_MENU_FACTS_READER`; the Uber override plus audit writes remain transactional, while no Catalog Prisma delegate crosses into Uber persistence. The production Uber persistence direct-access set for `MenuCategory`, `MenuItem`, `MenuOptionGroupTemplate`, and `MenuOptionTemplateChoice` therefore contracts **17 -> 15 -> 0**. No new public edge, schema/migration, runtime-debt allowance or machine-baseline change is introduced; Runtime remains **24**, Orders **1**, Identity **2**, Foundation **4**. PR #2263 final head `f001d37a` passed CI #5432 with the architecture gate and complete API/Web validation green, then squash-merged as `f7b8710a`.

2026-09-10 Phase 8 Slice 8.3A0 removes the reverse Orders -> External semantic-persistence tail before canonical Order read/transition contraction. Readiness audit found `UberOrderItemModifier` was write-only in production source: `OrderIngestionService` was its sole producer and no production reader existed, while the modifier facts actually consumed by downstream order/print flows remain in `OrderItem.optionsJson`. A pre-migration read-only DB inventory found 17 modifier rows across 12 OrderItems / 11 Uber orders and zero non-Uber rows. The user confirmed all current Uber Eats integration data is test-only and explicitly authorized destructive removal. The slice removes `NormalizedOrderItem.external.modifiers`, the ingestion `uberOrderItemModifier.createMany()` write, the `OrderItem.uberModifiers` relation, the `UberOrderItemModifier` Prisma model, and adds migration `20260910111500_contract_uber_order_item_modifier` to drop the table without `CASCADE`. PR #2264 source head `18034f19` passed CI #5435, including Prisma generation, architecture, API and Web validation, and squash-merged as `2589225d`. This does not alter the scanner's import-edge counts: External -> Orders remains **1** until 8.3B transition ownership contraction, while the semantic Orders -> External persistence write is eliminated. Deployment and active verification are complete: migration `20260910111500_contract_uber_order_item_modifier` is applied, the obsolete table is absent, and Test Store order `82A94` retained canonical modifier options through POS/printing while ACCEPT succeeded with Uber HTTP 200; Slice 8.3A0 is `PRODUCTION VERIFIED`.

Post-8.3A0 readiness on `dev@2589225d` inventories the remaining direct canonical Order reads in `uber-order-action-prisma.adapter.ts`, `uber-order-sync-prisma.repository.ts`, `uber-operations-prisma.repositories.ts` and `uber-order-import-prisma.adapter.ts`. Slice 8.3A is planned as a dedicated Orders-owned external-order facts reader/module using stable identities only, leaving status/amendment/lifecycle writes untouched. The current `findByExternalOrderId()` DB-UUID leak must contract to `orderStableId` before cancellation ownership moves. Slice 8.3B then owns the atomic ACCEPT/READY/CANCEL/DENY transition seam; Slice 8.3C owns cancellation amendment/refund/lifecycle semantics and will separately decide whether the write-only `UberOrderCancellation` table should be removed or retained with stable identity. No new direct-import/public-cycle allowance is authorized by this plan.

2026-09-10 Phase 8 Slice 8.3A establishes the Orders-owned canonical read boundary and is now merged. `ORDER_EXTERNAL_FACTS_READER` plus `OrderExternalFactsModule` provide provider-neutral stable facts; `ubereats.module.ts` adapts them to Uber action/sync/operations query ports for API and worker, while the worker does not import `OrdersModule`. All nine pure canonical Order read operations moved out of Uber persistence. The three write-coupled reads remained at the 8.3A merge point—two action-completion reads and one cancellation read—so 8.3B/8.3C atomicity was unchanged. The application-facing existing-order chain uses `orderStableId`, while the cancellation transaction resolves `Order.id` internally. Deleting the old Uber sync Prisma repository contracted `external-channels -> runtime-data-ci-ops` **24 -> 23**, reducing External total **31 -> 30**; External -> Orders remained **1** and public SCC remained empty. PR #2267 final head `9b996892` passed CI #5445, squash-merged as `51bf9091`, and merged-head CI #5446 also passed.

2026-09-10 Phase 8 Slice 8.3B is merged. Orders owns `ORDER_EXTERNAL_TRANSITION_COORDINATOR` and the narrow `OrderExternalTransitionModule`; the coordinator opens the shared transaction, executes an opaque same-transaction External extension first, then owns canonical `Order.status`, `makingAt` / `readyAt`, conditional-update re-read and idempotent `order.accepted`. `UberOrderActionPrismaAdapter.completeWithinTransaction()` retains only Uber action claimed-row validation, exact `taskId + PROCESSING + leaseToken` fence, provider HTTP success persistence and lease cleanup. `ubereats.module.ts` is the sole composition binding for `UBER_ORDER_ACTION_REPOSITORY`; both API and worker import the narrow Orders transition module, and the worker still does not import `OrdersModule`. The old deep `orders/order-lifecycle` import and all `tx.order.*` / `tx.opsEvent.*` accesses disappeared from the Uber action adapter. PR #2268 final head `24d034e7` passed CI #5448 and squash-merged as `29485a62`; merged-head CI #5449 also passed. The architecture scanner accepted removal of `external-channels -> commerce-orders-fulfillment`, so that direct debt is **1 -> 0**, External total **30 -> 29**, Runtime remains **23**, and public SCC remains empty.

2026-09-10 Phase 8 Slice 8.3C is **PRODUCTION VERIFIED** after explicit architecture and destructive-migration authorization. Orders owns provider-confirmed cancellation finalization through `ORDER_EXTERNAL_CANCELLATION_FINALIZER`: the owner validates `channel + orderStableId + externalOrderId`, reads canonical total/payment facts, atomically upserts the deterministic external-cancellation `OrderAmendment`, converges status to `refunded`, and appends idempotent `order.cancelled`. Uber persistence no longer opens a canonical cancellation transaction or touches `tx.order.*`, `tx.orderAmendment.*`, cancellation `tx.opsEvent.*`, or an Orders DB UUID; the dead top-level import `cancellation` input/branch is removed while provider detail parsing remains unchanged. Source/DB audit found `UberOrderCancellation` had one writer, zero readers and 21 test-era rows; every row had matching durable `UberWebhookInbox` evidence and `OrderAmendment`, with no orphan/missing parity rows. PR #2269 final head `35defb4b` passed CI #5453 and squash-merged as `982b4de1`; merged-head CI #5454/#5455 also passed. After the new runtime was deployed, Test Store order E3563 completed normally and Uber delivered real `orders.failure` event `4afc3ecf-f339-5a92-8eed-769d29f4cc7d`; it was processed in one attempt with no error and `refundCents=367`, while the legacy table stayed at 21 rows. The authorized migration `20260910131300_contract_uber_order_cancellation` was then applied successfully without rollback; the legacy table is absent, retained inbox/amendment evidence remains, all containers are healthy, and API/worker logs show no legacy/missing-table errors. Import-graph counts remain External -> Orders **0**, Runtime **23**, External total **29**, public SCC empty.

2026-09-10 Phase 8 Slice 8.4 is merged through PR #2271 as `466ae633`; merged-head CI #5464 passed API + Web. The evidence-driven audit found one uncovered L3 crash/replay side-effect gap in `eats.report.success`: CSV artifact filenames used `Date.now()`, so replay after artifact persistence but before report READY/inbox success could create duplicate physical files. The implemented change keeps the artifact store inside External Channels but derives deterministic artifact identity from `workflowId + logical section + content hash`, publishes via flushed same-directory temp file plus atomic hard-link, reuses byte-identical existing artifacts, and fails closed on content mismatch. No Prisma/migration, package, DI, provider wire, public-edge or scanner allowance changes were introduced; External -> Orders remains **0**, Runtime **23**, External total **29**, public SCC empty.

2026-09-10 Phase 8 Slice 8.5 merged through PR #2272 as `fb6f3bb8` and is **PRODUCTION VERIFIED**. OpsTicket persistence/query/retry no longer expands canonical `storeStableId` into provider UUID aliases; store-status alert dedupe no longer accepts provider-scoped ticket rows or legacy `OFFLINE` ticket context; menu availability no longer treats `uberStoreId` as a `storeStableId` alias. No Slice 8.5 data-cleanup migration is included: the inventoried 15 provider-UUID OpsTickets and one historical `storeId='default'` Reconciliation row, together with the rest of the current Uber test dataset, remain untouched until Uber Production Verification passes and a complete cleanup is separately reviewed. PR-head CI #5467 and merged-head CI #5468 passed API + Web; post-deploy verification confirmed canonical Operations/Reconciliation queries, POS pause/resume Store Status `200/SUCCEEDED`, item availability off/on `204/SYNCED`, clean identity logs and no new provider-UUID-scoped OpsTicket. This is a compatibility/identity contraction with **no context graph or machine baseline count change**: External -> Orders stays **0**, Runtime **23**, External direct debt **29**, public SCC empty.

2026-09-10 Phase 8 Slice 8.6A merged through PR #2275 as `f8896493`; PR CI #5476 and merged-head CI #5477 passed API + Web. `uber-merchant-provisioning.service.ts` and `uber-merchant-store-mapping.service.ts` now depend on application-owned `UBER_DIAGNOSTIC_LOG_PORT`; `UberTelemetryService` implements that log-only capability with `AppLogger`, while `diagnosticLog()` performs no `OpsEvent` persistence. The monotonic machine allowance contracts `external-channels -> architecture-foundation` **4 -> 2**, reducing External direct debt **29 -> 27**. The remaining two Foundation direct imports are infrastructure-only `getLogContext()` and `getUploadsAccountingDir()`. External -> Orders remains **0**, Runtime **23**, Identity **2**, and public SCC remains empty.

2026-09-10 Phase 8 closeout active verification found a menu-publish schedule wiring defect with **no dependency-graph effect**: Dry Run/formal Publish still synthesized seven-day `00:00–23:59` availability even though Slice 8.2A had already moved draft/read schedule ownership behind `UBER_BUSINESS_SCHEDULE_QUERY_PORT`. PR #2277 passed CI #5483, squash-merged as `574c5beb`, and merged-head CI #5484 passed. The merged forward-fix routes `UberMenuSnapshotPrismaAdapter` through that existing application port/Store-owned `STORE_SCHEDULE_READER`, maps canonical BusinessHour rows with `toUberServiceAvailability`, and makes `PublishUberMenuUseCase` consume `snapshot.serviceAvailability`. External -> Foundation remains **2**, Orders **0**, Runtime **23**, Identity **2**, total External direct debt **27**, and public SCC remains empty.

2026-09-11 Phase 8 Slice 8.6B closes the approved External Channels source/architecture scope with **no graph or machine-baseline change**. Consolidated final-state verification covered canonical menu publish schedule/timezone/tax, item/option restore-source-price audits, scheduled ACCEPT replay without duplicate canonical acceptance/print activation, immediate ACCEPT + READY, manual DENY convergence, 8.6A prep-time diagnostic logging without diagnostic-only `OpsEvent`, and zero active action/inbox leases after testing. One best-effort worker wake exceeded its 500 ms timeout but the durable inbox processed normally immediately afterward, so no lost-work condition was observed. Financial-report replay remains `CODE READY / LIVE TEST BLOCKED BY UBER CAPABILITY`; Production Client/Store cutover and pilot remain separate gates. Final External direct debt stays **27** (`architecture-foundation 2`, `identity-customer-benefits 2`, `runtime-data-ci-ops 23`; Orders direct debt 0) with `legacyPublicCycleComponents=[]`.

## Phase 4 final baseline and production verification

**Phase 4 — Identity / Customer / Benefits + Messaging Boundary Contraction** is complete and tracked in
`docs/archive/architecture/phase-4-identity-customer-benefits-messaging.md`. The final monotonic baseline after Slice 6
and the production-verified rollout records these direct-debt totals:

- payments-clover: **59**
- external-channels: **42**
- identity-customer-benefits: **33**
- commerce-orders-fulfillment: **30**
- store-operations-pos-print: **31**
- accounting-reporting-analytics: **25**
- catalog-pricing-offers: **15**
- messaging-notifications: **10**
- brand-store: **8**

The reduction in Orders/POS counts is baseline normalization of source debt that had
already contracted; it does not reopen those contexts as the next primary owner phase.
After Slice 2E-B, Payments/Clover at **59** is numerically above Identity/Customer/Benefits
at **37**, but that does not change the active Phase 4 owner scope. Slice 2E-A reduced Messaging
from **14 -> 10** by retiring SNS/SQS infrastructure; Slice 2E-B then removes the final direct
Identity -> Messaging pair, returns OrderEventsBus ownership to Orders and eliminates Uber's
Messaging bridge without recreating a public SCC. Identity, Commerce and External outgoing debt
now contract to **37 / 31 / 42** respectively. Slice 2E-B is merged via PR #2177 after final head
`dc07e820` passed CI #5137 and squash-merged as `718b2133`.

Slice 3 then contracts the internal Customer ownership surface without changing those counts:
`CustomerService` owns onboarding/profile/address/marketing-consent behavior, the retired
`MembershipOnboardingService` is deleted, and broad Membership reads no longer perform implicit
User creation/profile/PHONE_VERIFY mutations. Existing member HTTP routes stay unchanged,
Identity -> Messaging direct debt remains **0**, and the public SCC baseline remains empty. Slice 3
merged through PR #2178 after final head `73f7d2e1` passed CI #5140 and squash-merged as
`e813d918`.

Slice 4A then moves Staff list/update/invite administration and the self/last-active-admin invariants
from the Admin transport adapter behind the Identity-owned `STAFF_ADMINISTRATION` public port, with
`StaffAdministrationService` as its internal implementation. `AdminStaffController` no longer imports
Prisma or Prisma-generated role/status types and no longer owns invite delivery; the Identity owner
coordinates the existing `STAFF_INVITE_DELIVERY` public capability while reusing AuthService's
existing invite lifecycle. `AdminModule` also drops its historical direct Prisma provider and Staff
invite delivery wiring. This contracts Identity -> Runtime **14 -> 12** and Identity total
**37 -> 35** without adding a new direct Identity -> Messaging debt or reopening the public SCC. The
existing non-atomic active-admin count/update semantics and current ADMIN/STAFF transport behavior are
intentionally preserved. Slice 4A merged through PR #2179 after final head `f235893e` passed CI #5144
and squash-merged as `f91a849e`.

Slice 4B contracts Admin/member Customer/Security ownership without changing the numeric context graph.
Stage 1 merged via PR #2180 as `252cd26f` after final head `a2f52ddf` passed CI #5150.
Stage 2 merged via PR #2181 as `060e9417` after final head `f2cbf835` passed CI #5153:
`CUSTOMER_ADMINISTRATION` makes CustomerService the owner of Admin profile mutation/address reads, while
`ACCOUNT_SECURITY_ADMINISTRATION` owns stable-ID-scoped session/trusted-device management and
ACTIVE/DISABLED account status. `TrustedDevice.trustedDeviceStableId` is added through the authorized
additive migration; the browser-facing legacy `id` alias now carries the same stable identity rather
than the Prisma UUID. Identity -> Architecture remains **13**, Identity -> Runtime **12**, Identity total
**35**, Identity -> Messaging **0**, and the public SCC baseline remains empty. The TrustedDevice
migration was successfully applied to production when the consolidated Phase 4 rollout began on 2026-09-05.

Slice 4C is **PRODUCTION VERIFIED** via PR #2182 plus UUID recovery PR #2190. Final Slice 4C head
`7cb071ad` passed GitHub Actions CI #5158 and squash-merged to `dev` as `3119ce76`; recovery head
`8392e42f` passed CI #5182, squash-merged as `ccf0aee9`, and the merged dev source passed CI #5183. The approved
additive migration adds nullable `Order.userStableId`, deterministically backfills it from the existing
`Order.userId -> User.id` association with count/mismatch/orphan checks, and adds the
`(userStableId, createdAt)` index. The two existing `/admin/members/:userStableId/orders` and
`/top-items` transports move physically into Orders with the same guards/roles/response semantics;
Admin no longer queries Order/OrderItem persistence. Orders queries its own `userStableId` snapshot
and uses only the narrow Customer existence public capability to preserve `404 member not found`, so
no User DB UUID crosses the boundary and no Identity -> Orders public edge is introduced.
`OrdersModule` also switches its historical Membership module import to `membership/public-api`,
contracting Commerce -> Identity direct debt **5 -> 4** and Commerce outgoing total **31 -> 30** while
the public SCC baseline remains empty. The consolidated rollout exposed a historical persistence mismatch before this migration could complete:
production `Order.userId` is `TEXT` while `User.id` is `UUID`. The first Phase 4 migration applied successfully,
then `20260905145500_add_order_user_stable_id` failed with PostgreSQL `42883` and rolled back. Read-only production
verification found all **45/45** non-null `Order.userId` values are valid UUID text and map to `User.id`. The recovery
therefore adds ordered prerequisite `20260905144000_normalize_order_user_id_uuid`, models `Order.userId` as
`String? @db.Uuid`, converts it with `USING "userId"::uuid`, and deliberately adds no FK/NOT NULL/delete semantics
before retrying the untouched stable-ID migration. Production recovery completed successfully: `Order.userId`
is now PostgreSQL UUID, **45/45** member-linked Orders have matching `userStableId`, and orphan/mismatch counts
are **0**.

Slice 4D-A is **PRODUCTION VERIFIED** via PR #2183. Final head
`cec141ba` passed GitHub Actions CI #5162 and squash-merged to `dev` as `07dc1206`. The Identity-owned
`MEMBER_RECHARGE_VERIFICATION` public capability owns the existing `pos-recharge` member/contact
resolution, challenge/token lifecycle and Admin delegation boundary while `AdminMembersService` retains
the unchanged amount/token input validation and `LoyaltyService.applyTopup()` orchestration.

Slice 4D-H is **PRODUCTION VERIFIED** via PR #2184. Final head
`4d850ba1` passed CI #5165 and squash-merged as `7853e4f9`. Recharge Email/SMS share one Identity-owned
challenge policy and DB-backed per-member send budget (one per 60 seconds, five per rolling 24 hours).
SMS uses Messaging `PHONE_VERIFICATION_DELIVERY` only for delivery rather than delegating its challenge
lifecycle to `PhoneVerificationService`. New recharge codes use required `MEMBER_RECHARGE_OTP_SECRET`,
and non-zero six-digit generation uses `crypto.randomInt`. POS rejects backend `{ ok:false }` sends
without entering `code-sent`; the approved rollout remains an atomic cutover with no legacy-secret fallback.

Slice 4D-I is **PRODUCTION VERIFIED** via PR #2185. Final head
`d4b85e3a` passed GitHub Actions CI #5168 and squash-merged to `dev` as `b27ad8ce`. The new
Identity-internal `OtpChallengePolicyService` centralizes DB-backed cooldown/quota/supersession behavior
for Login 2FA, Phone Enrollment, Membership Login, Checkout, Email Verify, POS Recharge and generic Phone
Verification. `email_verify` contracts from 24 hours to 10 minutes; public membership-login/checkout flows
add a 30/hour IP spray budget; successful sends revoke older pending codes only after provider success;
failed provider sends revoke only the new challenge; and code-based verification consistently applies the
five-attempt revoke behavior. Generic Phone Verification no longer keeps process-local Map/timer rate-limit
state. Messaging remains delivery-only, with additive `ok/error` status on Auth challenge delivery.
No Prisma/dependency/context-import change is introduced. Expected numeric graph baselines remain
Identity -> Architecture **13**, Identity -> Runtime **12**, Identity total **35**, Identity -> Messaging
**0**, Commerce -> Identity **4**, with the public SCC baseline empty.

Slice 5A is **PRODUCTION VERIFIED** via PR #2186. Final head
`3b904dd1` passed GitHub Actions CI #5171 and squash-merged to `dev` as `c28df1b5`. The authorized additive
migration adds nullable `LoyaltyLedger.orderStableId`, deterministically backfills the existing Order mapping
with count/mismatch/orphan checks, and deliberately leaves the existing `(orderId, type, sourceKey)` internal
idempotency key plus nullable `orderId` in place. All order-linked Loyalty ledger writes dual-write the stable
identity inside their existing transaction; manual no-order adjustments remain identity-null.
`LOYALTY_LEDGER_READER` now returns the persisted stable identity directly, so both Admin Members and Membership
stop performing `Order.id -> orderStableId` enrichment. The normal order-create path allocates its stable ID
before Loyalty writes, while payment/refund/amendment/top-up paths reuse their already-known stable identity.
Consolidating Loyalty Runtime imports through `loyalty-prisma.ts` contracts Identity -> Runtime **12 -> 10** and
Identity total **35 -> 33**. No new public dependency edge is introduced, so the public SCC baseline remains
empty. Production migration verification later confirmed **89/89** order-linked ledger rows carry matching
`orderStableId`, the **2** manual no-order adjustments remain NULL, and orphan/mismatch counts are **0**.

### Phase 4 Slice 6 final dependency/SCC closeout — 2026-09-05

Final audit base is `origin/dev@0f58cf83` after Slice 5B merged through PR #2187. Final head `42891cf4` passed
CI #5174 and the merge SHA passed dev push CI #5175; both runs passed the Architecture baseline/SCC gate.

The final graph remains Payments/Clover **59**, External **42**, Identity/Customer/Benefits **33**, Store
Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**,
Messaging **10**, Brand/Store **8**. Slice 5B did not require a numeric allowance change because the new
`LOYALTY_ORDER_USAGE_READER` reused the already-existing Commerce -> Identity/Benefits direction.
`legacyPublicCycleComponents` remains empty and no reduced allowance is stale.

Slice 5B is **PRODUCTION VERIFIED**. Orders detail/public-summary, legacy Web
external-payment reconstruction and POS/receipt/email print now delegate order usage to the Benefits-owned
stable-ID reader. Production-source search finds `this.prisma.loyaltyLedger` only under `apps/api/src/loyalty/**`;
`orderStableById` and `getSettledBalancePaymentCentsForOrder` have no remaining source matches. The non-unique
`LoyaltyLedger(orderStableId)` read index is present through the separate additive migration
`20260905204500_add_loyalty_ledger_order_stable_id_index`, while the 5A migration remains untouched.

Two visible debts are intentionally deferred rather than hidden to force a lower number. First,
`MembershipService.getMemberSummary()` still reads Order/OrderItem persistence and deep-imports the Orders-
internal `OrderItemOptionsSnapshot`; that remains the **Identity -> Commerce = 1** allowance. Replacing it with
an Orders public reader while Commerce already consumes Identity/Benefits would recreate a public SCC, so it
requires a later composite read-model/orchestration ownership design. Second, Phase 3 Slice 2C remains
transaction-sensitive: Points/Balance COMMIT, Coupon COMMIT and Order creation still share the same Prisma
transaction, and both Benefits COMMIT implementations consume the supplied transaction client. Closeout does
not split that atomicity or expose `Prisma.TransactionClient` across a public boundary.

Loyalty's paid-settlement Order lookup and UUID-based refund rollback also remain part of its intentionally
retained internal `LoyaltyLedger.orderId` idempotency/refund implementation from Slice 5A; they are not a
Commerce-side read-owner leak and are not silently reclassified as closed debt.

Production rollout is complete. The failed 14:55 Order migration was marked rolled back, then 14:40 UUID
normalization, the retried 14:55 stable-ID backfill, the 19:30 Loyalty stable-ID migration and the 20:45 Loyalty
index migration all applied successfully before the new API/Web/Uber worker were activated. Post-deploy evidence:
TrustedDevice **2/2 populated + unique**; Order member identity **45/45 populated with 0 orphan/mismatch**;
LoyaltyLedger **89/89 order-linked stable IDs populated with 0 orphan/mismatch**, with **2** manual no-order rows
remaining NULL by design. Active member/Admin/OTP/points/balance/receipt/refund/POS-recharge smoke checks completed
without relevant 5xx/Prisma/OTP runtime errors. Recharge SMS is N/A under the current email-first account mix;
separate SMS Login 2FA negative/cooldown/success behavior was verified.

No further safe Phase 4 dependency contraction is identified. Phase 4 is **PRODUCTION VERIFIED / CLOSED** and the
final numeric baseline plus empty public SCC remain authoritative. The POS Order Management "full query" page bug
found during verification is separate: it loaded only the newest 30 Orders even though older production rows are
present, so its server-side historical query/pagination repair does not reopen Phase 4.

### Phase 5 Slice 0 Orders/Fulfillment readiness + characterization — 2026-09-05

Audit base is `origin/dev@a464c1c3` after PR #2192. Slice 0 changes tests and architecture documentation only: no
production implementation, public contract, Prisma schema/migration, dependency, active/closed compatibility path,
architecture allowance or provider wire behavior is changed. The compatibility review queue only records the
EventEmitter/outbox candidate as resolved without assigning a `compat_id`. The exact direct-debt totals therefore
remain Payments/Clover **59**,
External **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment
**30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains
empty.

The Phase 5 readiness inventory originally found Orders cross-owner persistence through Catalog `MenuItem`, Customer
`User`/`UserAddress`, Benefits `LoyaltyAccount`, checkout/payment `CheckoutIntent`, provider
`UberOrderItemModifier`, and the durable lifecycle's `PosPrintJob` existence probe. Phase 5 subsequently contracted
Catalog, Customer, Benefits and Print ownership. Phase 8 Slice 8.3A0 now removes the remaining test-era
`UberOrderItemModifier` dead write/schema after confirming there is no production reader and retaining the canonical
modifier snapshot on `OrderItem.optionsJson`; the production-sensitive `CheckoutIntent` seam remains outside this
slice. Historical concrete-service debts are tracked in the owning Phase records rather than treated as new edges.

Behavior coverage was locked before movement. Slice 0 added focused characterization for confirmed-payment
finalization, `createAmendment()`, Uber Direct request/response mapping, the then-existing guarded `paid -> making`
same-process prep fast path, and exact sequential AUTO print deduplication behavior. Slice 1E retains the guarded
status-write characterization but intentionally removes that prep-event side effect.

The Slice 0 in-memory/durable audit found no deliberate fan-out into both initial-print mechanisms. After Slices
1B-1E, the coexistence itself was removed: channel/provider acceptance records durable `order.accepted`,
`OrderPreparationService` writes `making + durable order.prep_started` atomically, and already-active orders do not append
another durable prep fact. Slice 2 then closes the print-handoff hardening debt: Orders no longer reads AUTO `PosPrintJob`
existence, Print owns AUTO/REPRINT/AMENDMENT identity and routing, per-target delivery is row-lock claimed before socket
emit, ACK/timeout are terminal-state guarded, stale DELIVERED rows recover after restart, and the Windows agent suppresses
repeated physical delivery by stable `jobId + target`. No private `OrderEventsBus` prep_started producer/consumer remains.
The former Uber Direct provider-durability debt is source-implemented in the 2026-09-19 post-modularization reliability slice as a direct replacement: the private `order.paid.verified` bus is removed, Orders durable dispatch is authoritative, provably safe failures receive up to 3 automatic retries, and UNKNOWN stays fail-closed with explicit Admin reconciliation. Production verification remains outstanding evidence, but there is no old/new dispatch compatibility route left to contract.

Detailed evidence and next-slice guidance are in
`docs/archive/architecture/phase-5-commerce-orders-fulfillment.md`.

### Phase 5 Slice 1A POS cash payment-summary snapshot readiness — 2026-09-05

Slice 1A is a backward-compatible additive contract/snapshot change and does not alter the measured context graph. The direct-debt totals remain Payments/Clover **59**, External **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains empty.

The POS cash browser now supplies optional `cashReceivedCents` on canonical `/pos/orders` creation. Orders validates it only for authenticated in-store cash orders, derives `cashChangeCents` from the server-calculated remaining cash tender using the existing POS upward-to-5-cent cash rounding rule, and persists only those two receipt-display facts in the existing `Order.paymentBreakdownJson`. `Order.totalCents`, tax, discounts, benefit settlement and refund semantics remain unchanged; in particular Slice 1A deliberately does not add in-store `externalCents`, so the existing Web external-payment reconstruction/refund interpretation is not broadened.

`PrintPosPayloadService` can now recover persisted cash receipt facts into the existing print payload, while the current browser `/print` transient fields remain valid for older PWA bundles. No lifecycle transition, `order.accepted` / `order.prep_started` producer, PrintJob kind, printer transport, Clover provider behavior, Prisma schema/migration or architecture allowance changes in 1A. The actual POS first-print convergence from `REPRINT:* + advance` to durable `accepted -> prep_started -> AUTO` remains Slice 1B.

### Phase 5 Slice 1B POS ordinary durable lifecycle cutover — 2026-09-05

Slice 1B changes runtime orchestration but **does not change the measured context graph or architecture allowance baseline**. Direct-debt totals remain Payments/Clover **59**, External **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains empty.

Canonical in-store creation now writes the Orders-owned durable `order.accepted` fact atomically with the paid Order, then asks the existing `OrderLifecycleOutboxProcessor` to drain after commit. The same durable path owns `making + order.prep_started` and AUTO first-print materialization. The POS payment browser no longer performs first-print `REPRINT:*` or the first `advance`, so the old create/print/advance orchestration is contracted rather than retained in parallel. The existing POS -> Orders operations boundary is expanded narrowly with store-scoped `activateImmediatePreparation()` so a manual `/advance` arriving while an in-store Order is still `paid` also joins that same durable path; later `making -> ready` advancement and explicit operator reprint remain separate store-operation capabilities.

This slice adds no new cross-context import: `OrdersService -> order-lifecycle`, `PosOrderOperationsService -> OrderLifecycleOutboxProcessor`, and the durable-origin marker inside Fulfillment are all Commerce/Orders/Fulfillment internal wiring. The existing Orders -> POS print-type/dispatch debt is unchanged and remains scheduled for the later Print ownership slice. No Prisma schema/migration, Clover/Web payment path, Uber provider behavior, dependency manifest, SCC member/edge or scanner baseline is changed.

The cutover is intentionally not represented as an active compatibility path: the user authorized no support for an old cached POS payment bundle after cutover. PR #2195 subsequently merged as `e4a783a5` after final head `c8ed5579` passed PR CI #5200. Under the repository-wide verification cadence adopted on 2026-09-06, Slice 1B does not carry a standalone post-deployment active-test gate; its runtime/printing/PWA coverage is accumulated into the consolidated Phase 5 closeout verification plan.

### Phase 5 Slice 1C Web/local durable lifecycle convergence — 2026-09-05

Slice 1C also leaves the measured context graph and architecture allowance baseline unchanged. Direct-debt totals remain Payments/Clover **59**, External **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains empty.

The Web payment path still creates a `paid` Order without `order.accepted`; acceptance remains a store-operation decision made by the existing auto-accept/manual `/pos/orders/:id/advance` flow. That decision now enters Orders through the narrow `PosOrderOperationsPort.acceptWebOrder()` capability. Orders locks the store-scoped paid Web Order and appends durable `order.accepted`. For IMMEDIATE Web orders, after acceptance commit the POS-facing orchestration synchronously invokes the same idempotent `OrderPreparationService` materializer used by durable replay, which atomically writes `making + order.prep_started`; the accepted-event 500 ms scan remains crash/restart recovery if eager preparation is interrupted. Once prep_started exists the lifecycle outbox is eagerly woken for AUTO materialization. Scheduled Web orders retain only the accepted fact until the existing scheduler reaches `prepStartAt`. The generic POS status route also redirects local `paid -> making` attempts into the corresponding durable Web/in-store command instead of the legacy direct status mutation.

No new cross-context import is introduced: the new port method, `OrderPreparationService` command and outbox wake are all existing Commerce/POS-public-boundary wiring. Fulfillment now suppresses memory-origin AUTO printing for both Web and in-store Orders, so their first print is durable-only; the memory prep channel remains temporarily for provider/legacy work outside Slice 1C. Web Clover charge/session/finalization, Uber runtime, PrintJob identity/protocol, Prisma schema/migrations and scanner/SCC baselines are unchanged. Slice 1C merged via PR #2196 as `61f5917d` after final head `3dc21e5d` passed PR CI #5204; merged-dev CI #5205 also passed. Its runtime verification scope is now accumulated into the Phase 5 closeout verification gate rather than a standalone Slice deployment test.

### Phase 5 Slice 1D POS Clover Terminal durable lifecycle convergence — 2026-09-06

Slice 1D contracts the pre-production Terminal finalization path onto the same Orders durable acceptance/preparation/AUTO-print lifecycle established by Slices 1B/1C. `OrdersService.createFromConfirmedPaymentSnapshot()` still owns the existing atomic Benefits tender COMMIT + Coupon COMMIT + paid Order creation transaction, but now appends the idempotent `orders.lifecycle/order.accepted` fact inside that **same** Prisma transaction. The outer Terminal orchestrator never receives or transports a transaction client.

`PosCardPaymentOrchestrationService` no longer imports `PrintPosPayloadService`, no longer calls `PosGateway.sendPrintJob()`, and no longer creates `PAYMENT_CHECKOUT:<attemptId>` first-print identities. New successful finalization and COMPLETED/recovery paths call the existing public `POS_ORDER_OPERATIONS.activateImmediatePreparation(orderStableId, storeStableId)` capability; that command requires the accepted fact, writes `making + durable order.prep_started` idempotently, and wakes the same durable AUTO materializer. `PosGateway` remains because the orchestration still owns best-effort POS card-payment status publication; realtime delivery is not part of this Slice.

Historical pre-Slice-1D Terminal prototype Orders are deliberately not backfilled with `order.accepted`: the existing-order branch in confirmed-payment finalization remains read-only. Therefore a historical COMPLETED recovery cannot create a new AUTO first print merely because the lifecycle implementation changed. New Slice-1D Orders have accepted atomically with creation, so retries after any crash between Order creation, checkout completion, preparation and printing converge through the same idempotent durable path.

This removes two direct Payments/Clover -> Commerce internal imports (`OrderDto` and `PrintPosPayloadService`) by replacing them with the existing Orders public surface while the still-deferred direct `OrdersService` confirmed-payment finalization call remains. The monotonic allowance therefore contracts `payments-clover -> commerce-orders-fulfillment` **10 -> 8**, and Payments/Clover total outgoing direct debt **59 -> 57**. The public SCC baseline remains empty. No Prisma schema/migration, package dependency, Web Clover Ecommerce behavior, Terminal provider/payment-state truth, UNKNOWN/reconciliation, refund, pricing/promotion or Benefits COMMIT semantics change.

Per the 2026-09-06 Phase-level verification cadence, Terminal payment/lifecycle/recovery/initial-print behavior is recorded as Phase 5 closeout verification scope rather than a standalone Slice deployment checklist. PR #2197 merged as `9a338704` after final head `04a4a5ed` passed PR CI #5207; merged-dev CI #5208 also passed.

### Phase 5 Slice 1E Uber durable lifecycle convergence — 2026-09-06

Slice 1E closes the final known store-facing bypass around the durable accepted/preparation lifecycle. Uber external ACCEPT still completes in the dedicated durable action worker and atomically records local `paid + orders.lifecycle/order.accepted`; no Uber wire/provider contract, webhook, worker composition, provider truth or action idempotency changes. The source change is on the POS/Orders side after that acceptance fact already exists.

A staff `/advance` or direct `/status -> making` request arriving while an accepted Uber order is still `paid` no longer falls through to generic `OrdersService` status mutation. The POS adapter resolves the existing Orders-owned fulfillment timing and routes IMMEDIATE orders to `activateImmediatePreparation()` and SCHEDULED explicit early-starts to `activateScheduledPreparation()`. Both commands require the durable accepted fact and write `making + durable order.prep_started` through `OrderPreparationService`; therefore staff cannot manufacture preparation before successful Uber acceptance.

With Web, ordinary in-store, Terminal and Uber paid entry points all on durable preparation, the old private same-process `order.prep_started` first-print channel has no production caller. Slice 1E removes its emitter/listener API and Fulfillment memory-origin branch. `OrderEventsBus` remains only for `order.paid.verified`, which still drives the explicitly deferred Uber Direct provider dispatch path. Initial `AUTO` printing is now reachable only from durable `order.prep_started`; explicit `REPRINT:*` and `AMENDMENT:*` operations remain independent.

This is same-context lifecycle contraction plus use of the already-public POS -> Orders preparation surface, so it adds no direct/public context edge and requires no baseline update. Direct-debt totals remain Payments/Clover **57**, External Channels **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains empty. The existing 500 ms lifecycle poll remains unchanged because the dedicated Uber worker cannot safely wake an API-process in-memory consumer; it continues to bridge/recover accepted immediate Uber orders until a later durable trigger design changes that boundary.

### Phase 5 Slice 2 Print handoff / dispatch idempotency — 2026-09-06

Slice 2 keeps the measured context graph unchanged while tightening the existing Orders -> POS/Print handoff. Orders/Fulfillment no longer chooses persistence `kind`; it emits only `INITIAL | REPRINT | AMENDMENT` intent through the existing public-surface listener. The POS/Print owner generates `AUTO`, fresh `REPRINT:<uuid>` and `AMENDMENT:<uuid>` identities and target routing. The lifecycle consumer no longer queries Print-owned `PosPrintJob`; successful INITIAL handoff is checkpointed with Orders-owned durable `order.initial_print_handoff`, so replay remains idempotent without a Commerce -> Print persistence read.

`PosGateway` now claims each target under a database row lock before socket emission. Only `PENDING/FAILED` can become `DELIVERED`; concurrent callers see the committed claim and cannot emit the same delivery. ACK and timeout use the same row-lock discipline, `COMPLETED` is terminal, and reconnect recovery turns stale `DELIVERED` targets into retryable `FAILED/ACK_TIMEOUT`. The unchanged printer wire envelope is hardened on the Windows agent by persistent/in-flight `jobId + target` deduplication, with a bounded local completion file written by temp-file replacement.

The POS amendment path is repaired in the same Print-ownership slice because it is an existing AMENDMENT handoff defect rather than a new cross-context capability. VOID/ADD/SWAP creates a kitchen difference ticket; combo components come from the immutable before/after OrderItem snapshots; labels use only the positive delta between before/after label plans; and amount or payment-method changes create a customer-only full-receipt REPRINT. Orders also centralizes normal-create and amendment-ADD option/component materialization in an internal `OrderItemSnapshotBuilder`; pricing/Daily Special/promotion stay in `calculateLineItems`, while amendment keeps its explicit unit price and does not invoke pricing policy.

No new cross-context import or public SCC member is introduced, and no architecture allowance is relaxed. Direct-debt totals therefore remain Payments/Clover **57**, External Channels **42**, Identity/Customer/Benefits **33**, Store Operations/POS/Print **31**, Commerce/Orders/Fulfillment **30**, Accounting **25**, Catalog/Offers **15**, Messaging **10**, Brand/Store **8**; the public SCC baseline remains empty. No Prisma schema/migration, package/lockfile, Web Clover, Uber wire/provider behavior or Benefits transaction semantics change.

### Phase 5 pre-Slice 3 Uber Direct dispatch-failure alert hardening — 2026-09-06

The previously dormant delivery-dispatch-failure notification is now wired to the active `FulfillmentProcessor -> UberDirectService.createDelivery()` failure path. Commerce owns the decision that an Uber Direct delivery creation failed, Identity exposes only active Admin alert recipients through a stable-ID public query, and Messaging owns bilingual template rendering plus channel routing. Alert delivery is email-first per Admin and falls back to SMS only when email is unavailable or fails; provider/recipient internals do not leak back into Commerce.

`OrdersModule` also switches its Notification module composition import to `../notifications/public-api`, so `commerce-orders-fulfillment -> messaging-notifications` direct debt contracts **4 -> 3** and Commerce total outgoing direct debt contracts **30 -> 29**. The new Fulfillment imports use registered Identity/Messaging public surfaces, so no new direct-debt allowance is created and the public SCC baseline remains empty. No Prisma schema/migration, package/lockfile, Uber Direct provider request/response contract, order lifecycle, payment behavior or external route changes. PR #2200 merged as `f9e0014b` after final head `0feb44fa` passed PR CI #5220; Phase-level runtime verification remains deferred to Phase 5 closeout.

### Phase 5 Slice 3 — Orders -> Messaging public boundary contraction — 2026-09-06

The remaining Order-ready and invoice delivery calls are now expressed as Messaging-owned public capabilities. `ORDER_READY_NOTIFICATION` receives only the already-resolved trusted contacts, Order presentation facts and stable customer identity; Orders retains eligibility/contact/locale policy while Messaging retains rendering and email-first/SMS-fallback delivery. `ORDER_INVOICE_DELIVERY` accepts a neutral Messaging-owned receipt snapshot, so Orders still builds the receipt while Email owns invoice rendering/provider delivery without importing the POS `PrintPosPayloadDto`.

The source graph therefore contracts `commerce-orders-fulfillment -> messaging-notifications` **3 -> 0** and Commerce outgoing direct debt **29 -> 26**. Removing the invoice renderer's POS DTO import also contracts `messaging-notifications -> store-operations-pos-print` **1 -> 0** and Messaging outgoing direct debt **10 -> 9**. Both zero edges are removed from the monotonic legacy baseline, and an explicit scanner guard prevents concrete Messaging imports or POS/Prisma/Commerce leakage from returning through the two public contracts. The public SCC baseline remains empty. No schema/migration, dependency, route, payment, pricing, refund, lifecycle, compatibility or provider-wire change is part of Slice 3. PR #2201 final head `90cddfd0` passed CI #5225 and merged to `dev` as `62790355`; Phase-level runtime verification remains deferred to Phase 5 closeout.

### Phase 5 Slice 4A — low-risk direct-edge + dead-code contraction — 2026-09-06

Slice 4A merged via PR #2202 as `6e2da654` after final head `09cdd74d` passed rerun CI #5228. Orders transport gets both session guards from `auth/public-api.ts`, and Orders geocoding uses the Brand/Store-owned `LOCATION_GEOCODER` public capability rather than `LocationService` / `LocationModule` internals. The Location owner keeps the concrete Google Maps HTTP implementation private and exports only the token-backed port; existing geocoding behavior is unchanged.

The same atomic contraction deletes verified uncalled `OrdersService` tails (`ensureLoyaltyAccountWithTx`, `normalizeDropoff`, `buildUberPickupOverride`, `dispatchPriorityDelivery`) and removes the obsolete `OrdersService -> UberDirectService` injection. The active Uber Direct provider path remains `FulfillmentProcessor -> UberDirectService` and is intentionally unchanged. The monotonic direct-import baseline contracts `commerce-orders-fulfillment -> brand-store` **2 -> 0** and `commerce-orders-fulfillment -> identity-customer-benefits` **4 -> 2**, reducing Commerce outgoing direct debt **26 -> 22**. Architecture guards prevent the old deep imports and dead tails from returning; the public SCC baseline remains empty. No Prisma schema/migration, dependency, HTTP route, Web Clover, Uber wire/provider, pricing, refund, lifecycle or Benefits COMMIT semantics change.

### Phase 5 Slice 4B — Catalog persistence contraction — 2026-09-06

Slice 4B merged through PR #2203 after final head `7f8c0c9f` passed PR CI #5232; squash merge `b8f838ff` then passed merged-dev CI #5233. Earlier CI runs exposed lint-only issues and one final `tx.menuItem.findMany` hidden-item read; the final source routes every protected Orders Catalog read through the stable-ID-only `CATALOG_ORDER_FACTS_READER` and the scanner rejects any `.menuItem.` delegate in those consumers. Catalog exposes the same public capability for hidden-item facts, immutable OrderItem materialization facts and current label/packaging configuration. Orders retains the Web-vs-POS hidden-item policy, immutable snapshot assembly and physical label-plan decisions; only persistence ownership moves behind Catalog.

`OrderItemSnapshotBuilder` no longer imports Prisma-generated Catalog models or reads `MenuItem`; its prior DB-UUID fallbacks are not carried into the public contract because all legitimate create/amendment paths already normalize business stable IDs. `OrderLabelPlanService` no longer reads MenuItem/packaging persistence and uses `packagingType.stableId` instead of a packaging-row UUID for its ephemeral internal instance key. The three Orders consumers are scanner-guarded against direct MenuItem persistence access and deep Catalog imports, while the public contract is guarded against Prisma/concrete-service/DB-ID leakage. This extends the already-existing Commerce -> Catalog public direction (`@shared/menu`) without changing the legacy direct-import table: Commerce remains **22**, Catalog remains **15**, and the public SCC baseline remains empty. No schema/migration, dependency, route, pricing/promotion, payment/refund, Benefits transaction or provider-wire semantics change.

### Phase 5 Slice 4C — Customer runtime read contraction — 2026-09-06

Slice 4C merged through PR #2204 after final head `3efd8930` passed PR CI #5236; squash merge `1f58f1a3` is the current `dev` base for the follow-up repair. Customer exposes `CUSTOMER_ORDER_CONTEXT_READER` through `membership/public-api.ts`; the existing `CustomerService` remains the single Prisma-backed owner for verified contact/language and saved-address lookup. Orders supplies only `userStableId` / `addressStableId`, and no User DB UUID, Prisma model or concrete Customer implementation crosses the public boundary.

Orders no longer reads `User` or `UserAddress` persistence directly. Order-ready member contact/locale fallback and delivery verified-phone/saved-address facts use the Customer public capability, while Commerce keeps trusted-contact precedence, delivery requirements and notification policy. `getByStableIdWithOwner()` now returns persisted `Order.userStableId` directly; the production Phase 4 stable-ID backfill already verified 45/45 linked Orders with 0 orphan/mismatch and all current member Order creation paths dual-write the stable identity.

This is hidden persistence-ownership contraction, so the direct-import table does not change: `commerce-orders-fulfillment -> identity-customer-benefits` remains **2** and Commerce total remains **22**. Those two counted direct imports are the still-deferred concrete `LoyaltyService` and `MembershipService` seam, not Customer reads. The public SCC baseline remains empty, and scanner guards prevent Orders from regaining User/UserAddress delegates or leaking Prisma/DB IDs through the Customer contract. No schema/migration, dependency, route, payment/refund, pricing, lifecycle, provider-wire or Benefits COMMIT transaction behavior changes.

Read-only production audit during 4C found a separate existing functional debt: both current `UserAddress.addressStableId` rows used the historical `a...` prefix, while Orders' existing `normalizeStableId()` accepts only canonical `c...` CUID values. Slice 4C-A fixes only the Customer-owned generator and its focused fixtures so new addresses use the canonical StableId format; Orders validation is not widened. The source repair merged through PR #2205 after final head `227643935d6c8ad02e39ef1b91fff176c49bb204` passed CI #5238, with squash merge `c02c3bac`; the two historical production rows have now been deterministically repaired by restoring the first character from `a` to `c`, and the saved-address resolution path is verified. This follow-up changes no imports, context ownership, direct-debt count, scanner allowance, or SCC baseline: Commerce remains **22** and the public SCC remains empty.

### Phase 5 Slice 4D — Benefits runtime read contraction — 2026-09-06

Slice 4D merged through PR #2206 after final head `4c6795de89e775dffd3228d8c9d34f617bf1c936` passed final PR CI #5242; squash merge `a88d82f7b5dd9917dd4789e965fa252e1b3fda7d`. It adds the Benefits-owned stable-ID-only `ORDER_BENEFITS_READER` for coupon-for-order projection, current payment-tender availability and loyalty-only redeem capacity. Member existence remains Customer ownership and Orders reuses `CUSTOMER_EXISTENCE_READER` to preserve the historical `member not found` behavior. Orders quote pricing, Web stored-balance validation and loyalty-only order eligibility consume those public owner capabilities; `createLoyaltyOnlyOrder()` no longer reads `LoyaltyAccount` persistence directly. Internal User/Coupon DB UUID resolution needed for Benefits facts stays inside the Benefits implementation, while Commerce continues to own pricing, promotion acceptance and insufficient-balance decisions. Normal checkout availability still excludes active payment holds; loyalty-only eligibility deliberately preserves the historical raw-account-points check.

The existing `LoyaltyService` and `MembershipService` direct imports are deliberately retained only for the preparation/transaction/mutation seam that cannot be safely replaced without changing atomicity: prepared-payment internal identity, same-transaction Tender/Coupon COMMIT + Order creation, transactional normal-order coupon/Loyalty reserve/deduct, and refund/amendment/paid-side-effect mutations. Therefore the monotonic direct-import table intentionally remains `commerce-orders-fulfillment -> identity-customer-benefits = 2` and Commerce total remains **22**; public SCC remains empty. The scanner instead prevents regression of direct `loyaltyAccount` reads, concrete tender/max-redeem runtime reads, DB-ID leakage through the new contract, and any expansion beyond the two preserved concrete member/coupon read call sites. No schema/migration, dependency, route, payment/refund, pricing, lifecycle, provider-wire or Benefits COMMIT semantics change.

### Phase 5 Slice 4E — Uber Direct provider implementation contraction — 2026-09-06

Slice 4E merged through PR #2207 after final head `4cc113e6b47bf95ac4a72a6a34c87eabe0143c1a` passed final PR CI #5245; squash merge `24e7976d1851788a3d80cae37f95f92b0d5ffb6f`. It removes the remaining production `FulfillmentProcessor -> UberDirectService` concrete dependency. Deliveries exposes `UBER_DIRECT_DELIVERY_DISPATCHER` plus stable request/result types through `deliveries/public-api.ts`; the existing `UberDirectService` implements the port internally, and `DeliveriesModule` binds the token with `useExisting` while exporting only that token. `OrdersModule` now composes Deliveries through the public surface rather than deep-importing `deliveries.module`.

Fulfillment still owns Uber-delivery eligibility and builds exactly the same `orderRef`, pickup code, manifest, destination and pickup-ready input. The provider adapter still owns HTTP/auth, payload transformation and response normalization, and Fulfillment still persists the returned `deliveryId` into `Order.externalDeliveryId`. The existing provider-create failure -> Admin alert behavior and the provider-success/local-persistence-failure distinction are unchanged; the latter remains log-only to avoid accidentally creating a duplicate provider delivery. The broader in-memory `order.paid.verified` durability/idempotency gap remains deferred.

This is a same-context provider-implementation contraction, so the numeric direct-import table does not change: Commerce remains **22** and public SCC remains empty. Scanner guards prevent `FulfillmentProcessor` from importing `UberDirectService`, prevent `OrdersModule` from deep-importing `deliveries.module`, keep the public dispatch contract free of Nest/Prisma/Http/concrete-service/internal Order DB IDs, and require `DeliveriesModule` to export only the token-backed capability. Existing Uber Direct characterization continues to lock provider wire behavior, while Fulfillment coverage locks the request handed to the dispatcher and the existing failure semantics.

### Phase 5 Slice 4F — Fulfillment / Print payload boundary contraction — 2026-09-06

Slice 4F merged through PR #2208 after final head `f6ca667c46d3a0e4783c6354ac9bdaea9f68569c` passed PR CI #5247; squash merge `3cc775f141ab08180e8d8751a519dc89ea173a93`. It makes the receipt/kitchen payload an Orders-owned public output contract. `PrintPosPayloadService` implements `OrderPrintPayloadReaderPort`, `OrdersModule` exports only `ORDER_PRINT_PAYLOAD_READER`, and the payload contract preserves the existing print shape without Prisma or POS implementation types. `FulfillmentProcessor` consumes the local Orders contract instead of a POS DTO.

The POS print-payload route keeps its existing route, store-scope check and response shape but now injects the reader token from `orders/public-api.ts`; it no longer deep-imports `PrintPosPayloadService`. The former POS-owned `print-pos-payload.dto.ts` is removed, eliminating its reverse deep import of Orders item-option snapshots. Print job identity, target routing, socket dispatch, agent wire payload and ACK/retry semantics remain unchanged.

The legacy direct graph therefore contracts in both directions: Commerce -> Store Operations **2 -> 0** and Store Operations -> Commerce **2 -> 0**. Commerce outgoing direct debt becomes **20**, Store Operations becomes **29**, both zero edges are removed from the monotonic baseline, and the public SCC remains empty. Scanner and focused architecture coverage prevent the DTO/concrete-service deep imports from returning.

### Phase 5 Slice 5A — Order invoice use-case decomposition — 2026-09-06

Slice 5A merged through PR #2209 after final head `7346ec58f66b03c38738a700edcee090f24c36df` passed final PR CI #5255; squash merge `3a37a6251ad5fde63dcd3f8275277cd1a8d9ae43`. `OrderInvoiceUseCase` extracts the invoice leaf from the broad `OrdersService`. Both existing invoice HTTP routes call the dedicated use case directly. It normalizes/validates the requested email, reads the Orders-owned print projection through `ORDER_PRINT_PAYLOAD_READER`, preserves the existing fulfillment mapping and delegates the unchanged invoice payload through Notifications-owned `ORDER_INVOICE_DELIVERY`.

`OrdersService` no longer owns invoice methods or injects either invoice delivery or the concrete `PrintPosPayloadService`; those dependencies were exclusive to this leaf. The use case remains internal to Orders composition and is not exported as a cross-context service. Focused characterization preserves recipient normalization, print-payload lookup, invoice delivery input and `invalid_email` fail-fast behavior. Scanner guards prevent the invoice leaf from being folded back into `OrdersService`.

This same-context decomposition changes no direct-import baseline: Commerce remains **20**, Store Operations remains **29**, and public SCC remains empty. Create/finalize/refund/amendment transaction behavior and the deliberately preserved Benefits transaction seam are untouched.

### Phase 5 Slice 5B — Ready-notification use-case decomposition — 2026-09-06

`OrderReadyNotificationUseCase` extracts the complete post-`ready` notification leaf from `OrdersService`. The status owner still validates `ORDER_STATUS_TRANSITIONS`, performs the compare-and-set status mutation, writes `makingAt` / `readyAt`, and owns paid/refunded side effects; only after a successful `ready` write does it fire `void orderReadyNotificationUseCase.handle(updated)`.

The new use case preserves the existing notification policy exactly: delivery orders are not notified; order number resolves from `clientRequestId ?? orderStableId`; member contact/language facts come through `CUSTOMER_ORDER_CONTEXT_READER`; checkout verified contacts outrank member contacts; only Uber orders may fall back to external order contacts; locale uses member language then checkout locale then `en`; delivery still goes through Notifications-owned `ORDER_READY_NOTIFICATION`; and structured success/failure logging keeps the same PII redaction. Its internal Promise chain preserves the old non-blocking timing semantics.

Persistence access needed only to interpret checkout metadata is composed through the existing Orders-local `orders-prisma` facade, so the extraction does not add a new Commerce -> Runtime source edge. The scanner prevents ready-notification policy, Notifications delivery symbols, contact/locale resolution and redaction from returning to `OrdersService`, prevents deep Notification/Email/Prisma imports in the use case, and keeps the use case internal to `OrdersModule`. Direct-import totals remain Commerce **20**, Store Operations **29**, Commerce -> Runtime **10**, with public SCC empty.

Before the main Identity/Messaging slices, the planned cross-phase readiness/contraction
work is now complete and production verified:

1. **Slice 0A — Admin PromotionRule ownership contraction.** Merged via PR #2163 /
   `aa302629` after final GitHub Actions CI #5092 passed. PromotionRule management
   validation/CRUD sits behind the Offers-owned `PROMOTION_RULE_MANAGEMENT` capability;
   Admin no longer owns Prisma or Prisma-generated rule types. Raw persistence remains
   behind the existing `PromotionsService` Prisma entry, so Catalog -> Runtime stays at
   `10`. The retired Admin service is deleted, focused characterization/mapping tests are
   present, the central scanner reserves the delegate to Offers, and Identity -> Runtime
   contracts `18 -> 16`. The authorized Admin response contraction also removes unused
   DB `id`/`createdAt`/`updatedAt`/`deletedAt` fields while preserving all business fields,
   routes and request semantics. Active Admin create/edit/refresh/delete verification was
   completed on 2026-09-04, so the original 0A ownership slice is production VERIFIED.
2. **Slice 0A verification hotfix — POS server-authoritative promotion pricing.** PR #2166
   merged as `bb833550` after final head `567a1aba` passed CI #5102. It adds a narrow POS
   pricing quote to the existing Orders public capability so the POS adapter displays
   automatic promotions and the retained staff manual discount from the canonical server
   quote before taking payment. The POS payment adapter is also contracted to local
   `channel=in_store` only: the staff UberEats channel selector/payment method and their
   legacy branches are removed, while Uber webhook/import/runtime remains unchanged. Active
   production verification on 2026-09-04 confirmed same-item BOGO pricing appears in POS,
   the staff manual discount remains separate and stackable, and the completed order/payment
   amount matches the server-authoritative checkout total. The hotfix is therefore
   **PRODUCTION VERIFIED**. This is a method/transport expansion plus adapter cleanup on an
   already-existing POS -> Orders public boundary; it introduces no new context edge,
   direct-import debt, SCC member/edge, Prisma ownership, or baseline change. Offers still
   owns promotion policy and Orders still owns order pricing truth.
3. **Slice 0B — Catalog -> Orders public-cycle edge contraction.** PR #2168 merged as
   `b2d42c32` after final head `739938c5` passed GitHub Actions CI #5107. The reverse
   dependency was exactly the two Offers imports of Orders-owned `Channel`. Promotion
   applicability now uses the Offers-owned `PromotionRuleChannel = 'web' | 'in_store'`;
   Orders performs one exhaustive boundary mapping (`web -> web`, `in_store -> in_store`,
   `ubereats -> no PromotionRule context`). The authenticated Admin PromotionRule editor
   exposes only Web/POS channels, and the owner validator rejects the historical dead
   `ubereats` configuration value. Production data was read-only audited before
   implementation and contained **0** PromotionRule rows whose `channels` array included
   `ubereats`, so no schema/migration or data rewrite was required. Active production
   verification on 2026-09-04 confirmed the Admin channel contraction, Web PromotionRule
   pricing, POS BOGO/manual-discount behavior and Uber selection isolation; Slice 0B is
   therefore **PRODUCTION VERIFIED**. Uber order ingestion/runtime/wire behavior remains
   unchanged and continues to persist provider-supplied order amounts through the separate
   ingestion path rather than SanQ PromotionRule evaluation.

The prior Store temporary-close codec item is no longer a Phase 4 Slice 0 task because
PR #2160 already moved that persistence encoding to Brand/Store and removed the final
`brand-store -> store-operations-pos-print` direct edge.

Slice 0B removed the public edge
`catalog-pricing-offers -> commerce-orders-fulfillment`; Orders therefore left the legacy
SCC while `commerce-orders-fulfillment -> catalog-pricing-offers` remained the correct
one-way pricing-consumer dependency.

Phase 4 Slice 1 removes the remaining owner-reversed
`messaging-notifications -> identity-customer-benefits` public edge by moving email
verification challenge/account ownership to Identity and leaving Messaging with delivery
only. PR #2171 merged as `afa1bff6` after final head `94955b27` passed CI #5116. The former
three-context Catalog / Identity / Messaging component is no longer strongly connected:
`identity-customer-benefits -> catalog-pricing-offers` and
`catalog-pricing-offers -> messaging-notifications` may remain as forward consumer flows,
but there is no return path from Messaging to Identity. The
`legacyPublicCycleComponents` baseline is empty and the monotonic SCC guard rejects any
future public edge that recreates the cycle. Production deployment/verification is
intentionally deferred to the Phase 4 batch rollout.

Slice 2A contracts Auth challenge delivery behind the Messaging-owned
`AUTH_CHALLENGE_DELIVERY` public capability. Auth keeps challenge/session/MFA lifecycle;
Messaging owns OTP configuration/template/provider dispatch. Auth's seven concrete
Email/SMS/Messaging imports disappear while the welcome-notification pair remains, so
`identity-customer-benefits -> messaging-notifications` contracts **22 -> 15** and total
Identity outgoing direct debt contracts **60 -> 53**. Known-user delivery now crosses the
public boundary with `userStableId`, not the internal User DB UUID. PR #2172 merged as
`c8e91303` after final head `29bf23b7` passed CI #5120; deployment remains deferred to the
Phase 4 batch rollout.

Slice 2B contracts the five remaining Phone Verification Messaging implementation imports
behind the dedicated `PHONE_VERIFICATION_DELIVERY` public capability. Identity continues to
own phone normalization, IP/daily rate limits, non-zero OTP/hash policy, `AuthChallenge`,
10-minute expiry, attempts/consume/token validation and `sms_send_failed`; Messaging owns
only messaging snapshot/template/SMS provider dispatch. The historical OTP template purpose
stays fixed at `verify`, while caller purpose remains challenge metadata and Messaging
metadata. `identity-customer-benefits -> messaging-notifications` contracts **15 -> 10** and
total Identity outgoing direct debt contracts **53 -> 48**. PR #2173 merged as `41428324`
after final head `d63bc307` passed CI #5123; HTTP routes, Clover phone-proof validation and
AdminMembers' current PhoneVerificationService dependency remain unchanged. Deployment stays
deferred to the Phase 4 batch rollout.

Slice 2C contracts Admin's four concrete Email dependencies into two narrow Email public
capabilities. Staff invite create/resend/revoke state remains in Identity/Admin while
`STAFF_INVITE_DELIVERY` delegates the existing invite email path. POS member recharge email
OTP keeps contact/profile matching, challenge lifecycle and recharge-token semantics in
Identity, while `MEMBER_RECHARGE_EMAIL_DELIVERY` owns the bilingual message body,
`MessagingTemplateType.OTP`, `pos_recharge_otp` tag and provider dispatch. The delivery
boundary uses `userStableId` rather than the internal User DB UUID. Admin no longer imports
`EmailService` or `EmailModule`; `identity-customer-benefits -> messaging-notifications`
contracts **10 -> 6** and total Identity outgoing debt contracts **48 -> 44**. PR #2174 merged
as `e27489cf` after final head `2c18e3c5` passed CI #5126; deployment remains deferred to the
Phase 4 batch rollout.

Slice 2D contracts Auth and Membership lifecycle notifications behind the narrow
`CUSTOMER_LIFECYCLE_NOTIFICATION` public capability. Auth retains the new-user decision and
maps only stable customer/contact/name/language facts for registration welcome delivery.
Membership retains the persisted marketing-consent decision and invokes subscription welcome
only after `email + marketingEmailOptIn` are true; the existing marketing opt-in coupon trigger
still runs afterward. Messaging retains template rendering, registration email-to-SMS fallback,
provider routing and audit metadata, but registration/subscription sends now link by
`userStableId` rather than the User DB UUID. `identity-customer-benefits ->
messaging-notifications` contracts **6 -> 2** and total Identity outgoing debt contracts
**44 -> 40**. PR #2175 merged as `0cb3ce11` after final head `a0fa3f85` passed CI #5130;
deployment remains deferred to the Phase 4 batch rollout.

Slice 2E-A retires the user-confirmed unused AWS SNS/SQS infrastructure. The SNS HTTP webhook
and SES SQS processor are deleted, MessagingModule no longer needs Prisma for SNS persistence,
and runtime SNS/SQS environment wiring is removed while AWS SES/SMS send providers remain
available. This contracts `messaging-notifications -> architecture-foundation` **4 -> 3**,
`messaging-notifications -> runtime-data-ci-ops` **9 -> 6**, and Messaging total outgoing direct
debt **14 -> 10**. PR #2176 merged as `7746402b` after final head `11f73e88` passed CI #5132;
deployment remains deferred to the Phase 4 batch rollout.

Slice 2E-B locally moves `OrderEventsBus` out of Messaging and makes it private Orders/Fulfillment
fast-path infrastructure while preserving the separate durable lifecycle outbox. Loyalty no longer
subscribes to that bus; Orders invokes the stable-ID-only `LOYALTY_ORDER_PAID_SETTLEMENT` public
capability in the existing Orders -> Identity direction, so the empty public SCC baseline remains
empty. The final direct Identity -> Messaging imports contract **2 -> 0**, Identity -> Runtime
contracts **15 -> 14**, Commerce -> Messaging contracts **8 -> 4**, and External -> Messaging
contracts **2 -> 0**. Totals become Identity **37**, Commerce **31**, External **42**, Messaging
**10**. Uber order ingestion drops its dead paid-lifecycle flag and no longer needs a Messaging
bridge in API or worker composition; Uber wire behavior remains unchanged. The existing internal
`LoyaltyLedger.orderId` UUID remains deferred persistence debt; the new public boundary carries
only `orderStableId`.

## Phase 1 boundary changes reflected here

- `@shared/order` now owns Order contracts directly; `@shared/menu` no longer
  re-exports Order contracts.
- Daily-special policy now belongs to Promotions/Pricing instead of `common`.
- StableId validation primitives now live in neutral `@shared/foundation`; API
  `common` re-exports that implementation for existing server callers and Web
  imports the foundation package directly. Menu/Order packages no longer own or
  re-export those primitives.
- Web regular JSON transport is guarded separately: one browser client, one
  App Router BFF, and one server-side API helper; raw/direct fetch exceptions are
  explicit architecture allowances.
- Existing cycles remain migration debt for later phases. Phase 1 did not create
  a new direct context pair; CI rejects any such regression.

## Phase 2 Brand/Store boundary closed

- `apps/api/src/store/public-api.ts` now defines the narrow canonical Brand/Store
  configuration read contract. It exposes stable store identity and canonical
  BrandConfig/StoreConfig facts, but not the Store database UUID and not Benefits
  policy fields that happen to be duplicated in `BrandConfig` during transition.
- `PrismaBrandStoreConfigReader` is the single registered Prisma reader for that
  snapshot. It reads `BrandConfig` plus `Store`/`StoreConfig`, fails closed when
  canonical rows are missing, and never creates fallback configuration.
- Configured store stable identity now belongs to the Brand/Store public surface
  as `resolveConfiguredStoreStableId()`. Existing Orders, Clover, POS, Admin and
  Uber callers were moved off `common/store-id.ts`, lowering direct
  architecture-foundation debt without changing the resolved store value.
- `StoreStatusService` no longer reads or creates `BusinessConfig`. Store schedule
  reads now go through the Brand/Store-owned `STORE_SCHEDULE_READER`, with
  `storeStableId` resolved to `storeDbId` only inside the Prisma adapter. The
  BusinessHour/Holiday hard-coded store UUID defaults are removed by the
  store-scope migration, and BusinessHour uniqueness is scoped to
  `(storeDbId, weekday)` instead of weekday globally.
- Accounting, Promotions, PublicMenu, AdminMenu, and Orders now read store-local
  timezone through the canonical Store snapshot. Public/Admin menu reads no longer
  create a default `BusinessConfig` row as a side effect; Orders also no longer
  creates `BusinessConfig` while resolving pricing or daily-special time.
- POS exchange-rate configuration now uses the combined Brand/Store snapshot:
  `StoreConfig.timezone` controls the store clock and
  `BrandConfig.wechatAlipayExchangeRate` supplies the existing manual fallback.
  The POS exchange-rate module no longer imports Prisma directly, while the
  externally visible fallback source label remains unchanged for compatibility.
- POS StoreStatus/Connectivity now uses the canonical Brand/Store boundary for both
  reads and writes. Timed-pause status/timezone reads, manual pause/resume, and the
  watchdog's recovery race re-check no longer query or mutate `BusinessConfig`.
  The guarded POS StoreStatus transport now carries its authenticated device
  `storeStableId` through reads, pause/resume writes, and timed-pause
  compare-and-set reconciliation instead of letting the Brand/Store owner infer a
  configured store. The deployment-scoped connectivity watchdog resolves its
  configured `storeStableId` once, scopes ACTIVE POS-device heartbeats to that
  Store relation, and passes the same explicit identity through StoreStatus and
  pause reconciliation. The public `/public/store-status` route keeps its existing
  deployment-store behavior but resolves that identity at the transport boundary.
  The timed auto-resume compare-and-set remains inside the Brand/Store writer so
  an outdated expiry task cannot clear a newer pause; each store CAS updates only
  its canonical StoreConfig because the former singleton BusinessConfig mirror has
  been fully removed. POS is architecture-gated against regressing to Prisma
  configuration delegates or implicit store selection.
- POS Orders and Daily Summary browser timezone context now comes from the guarded
  `/pos/store-context` adapter. `PosDeviceGuard` supplies the authenticated device
  `storeStableId`, and the adapter requests that exact Store snapshot through
  `BRAND_STORE_CONFIG_READER`; the POS browser no longer uses the implicit
  `/staff/store/config` fallback for its own store context.
- Orders historical NULL-store compatibility is contracted in the current batch after
  direct production verification found `Order.storeId IS NULL = 0`. Store-scoped Orders
  and scheduled queries now match only the explicit canonical `storeStableId`; scheduled
  preparation no longer admits a NULL store row. Accepted, reprint, and amendment print
  dispatch now fail closed with a structured missing-store error instead of routing an
  unscoped order to `resolveConfiguredStoreStableId()`. Architecture scanning registers
  the affected Orders paths and rejects those NULL/configured-store fallbacks returning.
- Admin Brand/Store transport now uses only the owner-aligned staff contracts. Canonical
  staff Web Store consumers require an explicit `storeStableId` and use
  `/staff/stores/:storeStableId/*` adapters backed by `BRAND_STORE_CONFIG_READER/WRITER`
  and the Store schedule ports. The selector writes a valid `?store=` context before
  Store settings load. The singular `/staff/store/*` compatibility routes and the
  legacy `/admin/business/*` config/hours/holidays/temporary-close transport are both
  removed; the standalone legacy `BusinessHoursModule` is retired with that transport.
  Admin no longer writes `BusinessConfig`, `BrandConfig`, `StoreConfig`,
  `BusinessHour`, or `Holiday` through Prisma directly. The Brand/Store owner writer
  now writes only canonical `BrandConfig`/`StoreConfig` rows. Mirror-off production
  verification and the fail-closed destructive contraction are complete: the Prisma
  `BusinessConfig` model, physical table, sync trigger, and sync function are gone.
- Uber menu schedule/tax and store-status source reads now cross the Brand/Store
  boundary through an Uber application-owned `UBER_STORE_CONFIG_QUERY` port. The
  sole Uber composition root wires that port to `BRAND_STORE_CONFIG_READER` for
  both HTTP and dedicated-worker runtimes; Uber persistence no longer reads or
  creates `BusinessConfig`. Active Uber admin/source labels now identify
  `StoreConfig` as the canonical timezone/tax source; provider wire behavior is unchanged.
  Uber architecture CI now rejects any production `.businessConfig` regression.
- Messaging configuration now caches the canonical Brand/Store snapshot instead
  of a Prisma `BusinessConfig` model and no longer creates configuration on read.
  Brand support contact fields feed message templates, while Store name/address/
  phone feed invoice contact details so support and store-phone semantics are no
  longer conflated.
- `BrandStoreConfigModule` is exported through `store/public-api.ts`; its reader
  and writer tokens, identity/contract implementation, composition module, and
  shared Prisma implementation stay owner-internal. Cross-context consumers wire
  the public module and inject the public tokens instead of deep-importing internals.
- The architecture scanner protects the public surface from cross-context deep
  imports, prevents the canonical reader/writer from regressing to legacy persistence,
  requires canonical writes plus temporary-closure CAS, forbids any API runtime
  `.businessConfig` delegate, requires the Prisma `BusinessConfig` model to stay absent,
  and pins the registered contraction migration to atomic fail-closed parity/dependency
  checks with trigger → function → table DDL and no `CASCADE`. It also keeps POS
  Orders/Summary browser store context on the guarded POS endpoint and prevents
  canonical Admin Store clients/settings or the staff transport adapter from
  restoring implicit `/staff/store/*` routes or optional `storeStableId` contracts.
- Admin remains an Identity/Customer/Benefits adapter path for dependency-map
  accounting, but its Business configuration persistence now crosses the
  Brand/Store public writer boundary. No new direct context edge is introduced.
- Admin POS-device management crosses the Store Operations/POS `public-api.ts`
  management boundary. The former Admin Prisma device service and Prisma-generated
  status/store UUID DTO dependencies are removed, lowering Identity/Customer/Benefits
  runtime-data direct-import debt by five. Canonical Web requests use only
  `storeStableId`/`deviceStableId`; `pos-device.admin-db-id.v1` is now contracted,
  so unscoped list aliases, inbound Store/device DB UUID translation, the POS
  compatibility port/provider, and the Brand/Store legacy DB-ID resolver are absent.

## Phase 2 Benefits loyalty policy reader/writer boundary closed

- `apps/api/src/loyalty/public-api.ts` exposes narrow `LOYALTY_POLICY_READER` and
  `LOYALTY_POLICY_WRITER` contracts owned by Identity/Customer/Benefits. Loyalty
  earn/redeem/referral rates, tier multipliers, and tier thresholds remain
  explicitly excluded from the Brand/Store public configuration contract even
  though transitional columns currently live in `BrandConfig`.
- Membership program rules, Admin member tier-progress thresholds, and all
  LoyaltyService policy reads use the Benefits snapshot backed by transitional
  `BrandConfig` columns. Transaction-bound reads remain inside their existing
  Prisma transaction through `getLoyaltyPolicySnapshotWithTx(tx)`.
- Admin Members policy saves now use `/admin/benefits/loyalty-policy`, whose
  Benefits-owned writer preserves the established rounding/non-negative rules,
  while tightening `redeemDollarPerPoint` to the existing business invariant
  `> 0`; Phase B writes `LoyaltyProgramPolicy`, the `BusinessConfig` compatibility
  copy, and `BrandConfig` in one transaction. The compatibility copies are still
  required because the existing DB trigger is one-way (`BusinessConfig` -> canonical
  config); allowing either transitional copy to become stale could revert Benefits
  values on a later unrelated legacy config write.
- The general Admin Settings page no longer declares or resubmits Loyalty policy
  fields. During the Benefits transition, legacy `PATCH /admin/business/config` and
  `PUT /admin/business/temporary-close` rejected all ten Loyalty keys with HTTP 400;
  the later Brand/Store transport contraction now removes those routes entirely.
  `AdminBusinessService` still does not import or invoke Benefits policy readers or
  writers, and repository-wide Web code remains gated from restoring the retired
  `/admin/business/*` transport or routing Loyalty policy through it.
- Admin Members now reads editable settings from `GET /admin/benefits/loyalty-policy`
  through the Benefits settings reader, while POS payment reads the runtime policy
  from `GET /pos/loyalty-policy` through a POS adapter protected by the existing
  Session/Role/PosDevice guards. Both browser consumers use the centralized Web
  Loyalty API client rather than the legacy Admin Business response.
- Orders quote/create redemption conversion reads `redeemDollarPerPoint` through
  `LOYALTY_POLICY_READER`; the points/cents arithmetic remains characterized in an
  Orders-owned pure helper. Orders delivery pricing, sales tax, store coordinates,
  Uber Direct enablement, and daily-special store-local timezone now read through
  `BRAND_STORE_CONFIG_READER`; Orders no longer reads or creates `BusinessConfig`.
  The architecture scanner registers Orders as a migrated Brand/Store consumer and
  forbids reintroducing the `BusinessConfig` symbol or delegate there.
- `benefits.business-config-loyalty-policy.v1` is **closed**. Phase A expanded and
  backfilled `LoyaltyProgramPolicy`, Phase B established transitional triple-write/parity,
  Phase C cut runtime reads to the dedicated row, and Phase D completed the persistence
  contraction. Editable settings, runtime/transaction reads, and writes now use only
  `LoyaltyProgramPolicy`; `BrandConfig` and `BusinessConfig` no longer contain Loyalty
  policy columns; `syncBusinessConfigToCanonicalConfig()` contains no Loyalty propagation;
  and the architecture scanner rejects both application regression and reactivation of
  this persistence compatibility. Production direct verification covered Admin policy
  change/restore, POS policy load, Web pure-points order plus exact refund reversal,
  public membership rules, unrelated Store write/restore, database metadata, and the
  relevant error logs.
- `brand-store.business-config.v1` is **closed**. The application cutover and mirror-off
  production proof completed first, then migration
  `20260902044000_contract_brand_store_business_config` rechecked the 29 overlapping fields,
  expected trigger/function binding, row counts, and database dependencies under locks before
  dropping trigger → function → table without `CASCADE`. Post-deployment verification on
  2026-09-02 confirmed `BusinessConfig`, `BusinessConfig_sync_canonical_config`, and
  `syncBusinessConfigToCanonicalConfig()` are absent while `BrandConfig`, the configured
  Store, and `StoreConfig` remain intact. An Admin Brand PATCH persisted the new canonical
  exchange rate `5.2`; POS pause/resume both returned 200, Uber status sync succeeded in both
  directions, final StoreConfig state is open, and API/worker error scans were clean.

## Phase 3 Catalog / Pricing / Offers started

- Phase 3 Slice 1 is tracked in
  `docs/archive/architecture/phase-3-catalog-pricing-offers.md`.
- Orders now consumes Pricing only through `apps/api/src/promotions/public-api.ts`.
  The public surface exposes the existing promotion evaluator/types plus a narrow
  `PROMOTION_CONTEXT_READER`; `OrdersService` no longer imports the Pricing
  service, evaluator, engine or coupon adapter internals directly.
- The corresponding architecture allowance
  `commerce-orders-fulfillment -> catalog-pricing-offers` is removed from the
  baseline, contracting that direct-import debt from 5 to 0.
- Loyalty's two promotion-engine imports and Admin's Promotions module wiring now
  use the same public surface, lowering
  `identity-customer-benefits -> catalog-pricing-offers` from 10 to 7 in Slice 1.
- Slice 2 adds an explicit `apps/api/src/benefits` owner root and Benefits-owned
  coupon claim/trigger/admin-issuance contracts. `CouponsModule` is no longer
  global and exports only those narrow tokens instead of concrete services.
- Auth, Loyalty, Membership, Promotions and Admin now consume coupon-entitlement
  behavior through `benefits/public-api.ts`; CouponTemplate/CouponProgram
  validation and CRUD are exposed through `coupons/public-api.ts`. The remaining
  `identity-customer-benefits -> catalog-pricing-offers` allowance is therefore
  removed, contracting that direct-import debt from 7 to 0. Removing Admin's two
  direct Prisma imports also contracts `identity-customer-benefits ->
  runtime-data-ci-ops` from 23 to 21.
- The legacy Coupon implementation stays physically under `coupons` until its
  Prisma/Messaging dependencies can be contracted without raising another debt
  allowance. Slice 2 itself left Payments-facing coupon HOLD/COMMIT/RELEASE unchanged.
- Slice 2B is **MERGED** via PR #2139 / `6a022c8c`. Unified Payment preparation now
  injects Benefits-owned Points/Balance and Coupon reservation ports, and the POS
  payment composition module imports the Benefits public reservation module instead
  of `LoyaltyModule` / `MembershipModule` directly. Coupon HOLD carries
  `userStableId` rather than the snapshot's internal User DB UUID. Four production
  deep imports disappeared, lowering `payments-clover -> identity-customer-benefits`
  from 17 to 13; CI architecture/lint/build/test gates were green before merge.
- Slice 2C is **DEFERRED** after a 2026-09-03 readiness audit. The transaction-bound
  COMMIT remains inside `OrdersService.createFromConfirmedPaymentSnapshot()` because
  Points/Balance COMMIT, Coupon COMMIT and Order creation currently protect one
  atomic Prisma transaction. Replacing only the two COMMIT calls would not remove
  the broader `OrdersService` Benefits dependency, while splitting the transaction
  or publishing `Prisma.TransactionClient` would violate the current transaction
  boundary rules. Revisit only after a safe transaction-scoped capability exists.
- Slice 3 is merged via PR #2141 / `a29aae1d`. Admin menu CRUD/read-model/application
  decisions now live in Catalog-owned `CatalogAdminService` exposed via
  `menu/public-api.ts`. The legacy `AdminMenuService` is deleted; Admin
  controller/module no longer own Prisma or Brand/Store configuration reads. The two
  removed Admin Prisma imports contract `identity-customer-benefits ->
  runtime-data-ci-ops` from 21 to 19. A new Catalog Prisma import is offset by
  deleting the redundant local `PrismaService` provider from `PromotionsModule`, so
  `catalog-pricing-offers -> runtime-data-ci-ops` remains 10 rather than increasing.
- Slice 3's temporary Admin availability/provider coordination is contracted by
  Slice 5. `AdminMenuAvailabilityOrchestrationService` is deleted; Admin menu now
  consumes a public application orchestration surface and no longer wires
  `UberEatsModule` directly. Catalog availability facts are exposed through a narrow
  public reader that Uber composition adapts into an application query port;
  `UberMenuAvailabilityPrismaAdapter` no longer reads Catalog `MenuItem` /
  `MenuOptionTemplateChoice` Prisma delegates and stays DB-only for Uber mapping /
  OpsTicket facts. The fixed-component
  `publishToUberEats` provider-capability restriction now lives in orchestration
  rather than `CatalogAdminService`. Removing the old Admin service's foundation
  logger import and Admin module's direct `UberEatsModule` wiring lowers
  `identity-customer-benefits -> architecture-foundation` from 14 to 13 and
  `identity-customer-benefits -> external-channels` from 2 to 1. The replacement
  cross-context calls use public surfaces, so no new debt pair is introduced. The
  scanner is tightened to prevent the old Admin/provider and Uber/Catalog persistence
  paths from returning. Production Web Clover, Prisma schema/migrations and Uber
  wire contracts remain unchanged. Active verification passed item permanent OFF/ON,
  temporary-today availability and option OFF/ON. PR #2148 removed the stale
  `isAvailable` field from ordinary Admin item saves; after hard refresh, final
  verification at 00:11:00/00:11:05 Toronto observed two normal item PUT 200s and zero
  Uber availability updates in the surrounding minute. Slice 5 is production verified.
- Slice 5B locally contracts Daily Special ownership into Offers. The existing
  `PromotionsService` implements the new `DAILY_SPECIAL_OFFERS` capability and remains
  the sole `MenuDailySpecial` persistence owner for store-time activation/effective
  pricing without adding a new Prisma direct edge. Catalog supplies only item stable-ID/base-
  price facts; Admin full-menu/list/bulk-write composition lives in `application/menu`,
  and Public Menu / Orders consume the Offers public capability rather than the
  `menuDailySpecial` Prisma delegate. `CatalogAdminModule` isolates the reusable Catalog
  owner provider so Uber worker availability composition does not inherit HTTP-side
  Daily Special/StoreConfig wiring. The central scanner now reserves
  `MenuDailySpecial` Prisma access exclusively for the Offers service. No direct debt
  pair/count is expected to change because replacement traffic uses public surfaces.
- Slice 4 is merged via PR #2142 / `3629bc3b`; coupon-issued notification requests
  now cross the Messaging public boundary. `CouponProgramTriggerService` injects the
  `COUPON_ISSUED_NOTIFICATION` port from `notifications/public-api.ts`, maps the
  current User/CouponProgram records into a narrow snapshot, and no longer imports
  `NotificationService`. `CouponsModule` also imports `NotificationModule` only via
  the public surface. Only `userStableId` crosses the public boundary; `EmailService`
  resolves the existing internal `MessagingSend.userId` relation inside Messaging
  persistence. Removing both former deep imports contracts
  `catalog-pricing-offers -> messaging-notifications` from 2 to 0, and the baseline
  allowance is deleted so any direct edge in that direction now fails CI.
- Pre-Phase-3 Uber boundary hardening is now **PRODUCTION VERIFIED** (2026-09-03):
  - PR #2130 / `32d3925f` contracted Uber Store Policy ownership so order admission
    reads auto-accept/allergen policy through `UBER_STORE_CONFIG_QUERY` ->
    `BRAND_STORE_CONFIG_READER` instead of persistence-adapter policy methods.
  - PR #2131 / `4b615f49` contracted Uber store identity naming: SanQ store context
    is explicitly `storeStableId`, provider identity remains `uberStoreId`, and
    persistence still writes the SanQ stable ID into `Order.storeId`.
  - PR #2132 / `0c0a678e` exposed Orders ingestion through the public
    `ORDER_INGESTION` boundary, removed Uber's concrete `OrderIngestionService`
    dependency, preserved the same-transaction Uber action/cancellation callback,
    and lowered `external-channels -> commerce-orders-fulfillment` from 5 to 1.
  - Active production/sandbox verification covered auto-accept ON, auto-accept OFF
    with manual acceptance, immediate order completion, Uber cancel/refund, and a
    scheduled order moving from scheduled queue into active preparation. The
    scheduled activation produced one print job with kitchen/customer delivery
    ACKs; three test orders persisted under `4750_Yonge_Street`, no duplicate
    ingestion was found, webhook processing completed on first attempt, and the
    Uber worker error/warn/failure scan was clean.
  - The allergen DENY_LIST case is recorded as **N/A (Uber Test Store limitation)**
    because the sandbox customer flow does not expose an allergen-entry control;
    it is not a failed verification item.
- PR #2134 / `e69b913d` fixed the Admin Uber pending-order read contract/UI mismatch:
  `orderStableId` and `totalCents` are returned again, `pickupCode` is exposed, and
  the table now shows a human-readable pickup code while truncating the two long
  IDs. CI is green; production UI re-verification remains pending the next deploy.

## Carried debt outside Phase 3 Slice 2

- `web.api-envelope-direct-payload.v1` was closed on 2026-09-02. Checkout now has
  zero regular JSON browser direct fetches, and the architecture scanner no longer
  carries a Checkout allowance.
- Payments/Clover is no longer frozen as one context. The dependency counts above
  are unchanged by this documentation-only policy revision. POS Clover Terminal is
  active pre-production modularization work and may be structurally contracted
  before real-device access returns when production Web Ecommerce behavior is
  unchanged. The current Web Clover path remains guarded production; a Web-impacting
  modularization change is allowed only when it is a documented critical blocker
  and must carry focused regression coverage plus post-deployment active payment
  verification before being marked production verified.
- A central chronological modularization index now lives at
  `docs/architecture/modularization-worklog.md`. Creating the worklog and making it
  a required per-slice progress record is documentation governance only and does
  not change the dependency counts or architecture baseline in this snapshot.
- Phase 2 Brand/Store identity and configuration contraction is **CLOSED** at
  `origin/dev@0917f66c`. `brand-store.business-config.v1`,
  `benefits.business-config-loyalty-policy.v1`, `pos-device.admin-db-id.v1`, and
  `brand-store.default-store-identity.v1` are all closed. The final Phase 2 Uber
  persistence migration removed the eight implicit `storeId` database defaults and
  post-deploy verification proved explicit `4750_Yonge_Street` Reconciliation
  persistence, successful POS pause/resume Uber status sync, successful published-item
  availability sync, zero new `storeId='default'` persistence, and clean API/worker
  error scans. The earlier decision to preserve historical Test Store identity compatibility
  until Production cutover was later superseded by Phase 8 Slice 8.5: that slice
  contracts the provider-ID compatibility source without reopening the already-closed
  Phase 2 ownership decision. The test records themselves remain intentionally retained
  until Uber Production Verification passes, when the complete Uber test dataset will
  be handled by a separately reviewed cleanup.

## Reading the graph

- A count is debt, not permission to add more coupling.
- When a PR removes a direct import, lower/remove the matching baseline in the
  same PR so the dependency cannot return.
- New cross-context work must target the owner's `public-api`, `contracts`, or
  `ports` surface.
- Recompute this snapshot at every phase boundary; a new cycle, new direct pair,
  or ambiguous identity field blocks phase closure.
