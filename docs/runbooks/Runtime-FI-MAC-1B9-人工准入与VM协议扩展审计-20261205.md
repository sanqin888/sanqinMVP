# Runtime FI-MAC-1B9 — 人工批准原件、VM 快照协议兼容与有限等待窗口审计（2026-12-05）

> **当前状态（2026-12-20 UTC）：F8_F9_FORMAL_INSTALL_FAILED / R1–R4_ORIGINAL_SERVICE_RESTORED / F10_A_MERGED_DEV_CI_VERIFIED / F10_B1_SCOPED_LAB_CONTRACT_REPRODUCED / F10_B2_LOCAL_REVIEW / PRODUCTION_NO-GO。** 见 §0T.11；F8/F9 未取得冻结后 Challenge、OFFHOST ACK 或工具安装，失败 Attempt 禁止重交。F10-B1 PR #3134 三组真实隔离 lab 均失败，证实 Docker 28.0.4 弃用 flag 的 stdout 回执合同缺陷，历史生产版本与原始 stdout 未证，非唯一根因结论。F10-B2 固定 `-t 30` 候选待远端审阅及全部实际 CI，非生产许可。旧业务恢复不等于首装或 G5，历史完整 Lab 豁免非 PASS、D4 deferred、restoreProven=false。

## 0T. 2026-12-18 UTC — R6-E5 现场阻断、安全退出、F1/F2/F3 已合并与 F4 全链路审计

### 0T.1 已发生事实（操作者回执）

- R6-I PR #3120 合并 dev@0092e247。正式 main S d3acff2389f0804d3c5effd40ea2dd6405011a64，CI run 50140103973 / publish run 50148834768；Kit 6672e2ded8ef51510ecc56f72c6948636cd6588012d3bb12960f133877368c58，RID 0ce41055e99560e7a97dd0ab825ccc70bd85a5f3edb231ed8cd25c000751d3a7；Mac 五源/Kit/VM 材料审核通过。独立只读 Host Preflight 117 秒 RC0、三次完整 baseline 与 Recovery Capture 到达，全部权限位仍为 false。用户授权维护窗；Google Drive 额外远端读取两次 quota 403，用户仅豁免该读取校验；本地三备份 gzip 通过，新 pre-maintenance Lightsail snapshot Sanq-AWS-FI-d3acff23-pre-20261217 available，非冻结后 Challenge snapshot。Origin/PUBLIC 矩阵经重检 32/32，各 Nginx 维护、Clover/APT 隔离和两精确 argv grant 通过。
- 05:12:15Z 单次正式 E5 授权窗开始；Mac attempt durable SHA dfc6bcc5e9b83db801929f137bb891cf4d93d0781efa618395f3acda54660aef，offhost empty。Manager invocation 5c5ad69d439b4186b25c241fdc332c83；05:14:41Z INSTALLATION_INTENT，05:15:13Z TEMPORARY_GATES，05:15:36Z HOST_PREFLIGHT/SYSTEMD CONTRACT_REJECTED；05:15:59Z STOP_POST/ORIGINALS CONTRACT_REJECTED；failed unit MainPID/ControlPID=0，Mac evidence RC1。唯一 IID 30d6a225772042b66c8e5146514265f63a961c567f2ac34cf1ff2345f7c7fff8 仅 intent.json、active.json 绑定匹配，三临时 gates 已加载、文件摘要准确；writers/task-originals、冻结后 Challenge/Offhost、恢复归档与工具写入未观察到。四原容器 ID/StartedAt/always 保持，原 17 Runtime 字节与 canonical Manifest 18/18、十新文件 absent，双锁 idle。
- 经独立授权 I3 安全退出：双锁中保留完整事故证据至 /root/sanq-r6e-window-20261218/r6-e5-safe-exit；精确两 grants、三 gates 撤回；daemon-reload、归档原 intent/marker/namespace、不重提、不重启容器、不整机恢复。I4 原 Nginx 两文件与备份匹配、3/3 readiness、备份 timer active。I5 经独立授权于 08:12:40Z 还原原 Nginx 整体 digest 2fbddabd…、原 Clover 容器及 APT timers，apt-daily-upgrade catch-up activating；四业务容器 generation 不变，3/3 local 和公网 health/ready/menu/API 4/4 HTTP200，首页原始308（跟随目标与人工业务验收仍待回执）。MCP 只读观察四原容器健康。事故技术退出成功不等于新 Runtime 安装、G5 或 restoreProven；原 Attempt、旧 failed unit、原件及保护快照保留。

### 0T.2 F1 — 同 installer owner、内部原子比较（已合并 dev）

- 现场 05:24Z 两服务的已加载 ExecStart 显示精确的 start_time=[n/a]、stop_time=[n/a]、pid=0、code=(null)、status=0/0，门禁 bytes/路径正确、NeedDaemonReload=no。旧 _temporary_gate_systemd_parity 仅消除 owned DropInPaths/ExecStartPre 及 handover 既有 reload 差异，仍将包含执行历史的原始字段整体 hash 对比。daemon-reload 清除历史导致误拒是强假设；本次未取得 reload 前原始 ExecStart 全值，未证明具体实际拒绝子条件，不宣称已复现真实 PID1。
- 仅首装 owned gate 流程在首次严格 baseline 捕获 docker.service / sanq-backup.service 的原始 ExecStart，生命周期仅当前内存；首次临时闸门加载后、writer freeze 复核及永久 handover 共用一个比较规则。原值完全相同直接匹配；若变化，仅允许可严格解析的单条 Jammy ExecCommand、静态 path/argv/ignore_errors 前缀逐字节相等且完整历史变成现场观察的精确清零形态；所有其他新历史、命令变化、未知/多记录拒绝。对比投影回原值并核原 baseline 哈希，未删除动态信息、未降低未加载 gate 时的严格原始比较。原始 Recovery capture/host raw commands/digests/离线 replay 与 v1 合同、其他 loaded/disk/ownership/双锁/来源/预算/冻结原件/权限/进程及完成条件保持，不增加请求或交付件。
- 离线 regression 新增单元级 exact/cleared、未知/多记录、path/argv/ignore_errors/PID/status/时间等反例，owned gate load 的两服务 reset 与原 raw digest 保持、实际 argv 改变阻断；扩展 Jammy sparse/running socket 的完整模型至 freeze/permanent handover。分支 fix/runtime-r6-f1-systemd-parity，基于 dev@0092e247；[PR #3122](https://github.com/sanqin888/sanqinMVP/pull/3122) head `59894207e04cc863f8d5a7e02785e33ffc39e4ff` 经 [CI #7969](https://github.com/sanqin888/sanqinMVP/actions/runs/50291911183) SUCCESS（4 成功、6 按范围跳过；Mac 3.14.10、默认 Release、3.10 Release、Runtime、C1 3.12.15 离线均成功），已 squash 合并 dev `f324a05b31cecf88b48d838a249018a0344ef2ea`；无本地测试、主线晋级或生产写入。具备权限的非生产 Jammy 249 环境应观察同一代服务 reload 前/后完整属性、证明命令静态不变及 reset 形态、负例阻断，并在新正式首装前审阅真实链路；不在生产发起诊断 reload。

### 0T.3 F2 — 部分事务原件的失败诊断（已合并 dev）

- 审阅原 StopPost 路径：完整 intent/writers/task-originals 及同一 InvocationID 双摘要仍是原 ID 失败 containment 的必要条件；正常 clean audit 仍须七项完整清单和 marker 缺失。临时 gates 加载后、writer 持久化前的失败可能留下 intent/marker；writer 已写但 handoff 失败也可能留下部分库存。仅 intent/marker 没有 InvocationID，缺失原件本身不能证明尚未冻结、从未写工具、gate 是否完整加载或无外部修改。不能自动补写 handoff、重新发现容器、解除 gate/marker、归档或恢复营业。
- 在已验证失败退出的原 cleanup 路径、原两锁与五源码 FD 中，仅对唯一准确 IID、严格私有 canonical intent＋绑定 active.json、固定 source/RID/旧 Runtime source 相符的两种**精确库存**增加诊断：`STOP_POST/INTENT_MARKER_ONLY`（run 内仅 intent.json，maintenance 仅绑定 marker），`STOP_POST/WRITERS_WITHOUT_HANDOFF`（run 内仅 intent.json 与通过 intent digest 校验的 writers.json）。沿原 300s check 重核 manager/status/来源、retained materials、原路径/锁/文件身份与内容及完整库存；仅复核通过后选择固定 check 标签，主动抛出 contract rejection，不 yield 可执行 originals 上下文。不存在、错配、未知辅助记录、clean exit 缺原件、漂移仍阻断；已有关联完整路径及原错误结果不变。
- 两标签只经既有非阻塞 bounded journal 的 BLOCKED/CONTRACT_REJECTED 记录；不证明停写、同代次事务归属、清理完成或无变更，不增加 stdout/evidence JSON、持久字段、CLI、sudoers、回退或执行许可。真实 journal 不可用仍保持 RC1。操作者按同一 source/RID/InvocationID 只读状态与原件检查；独立核 manager PID 与两锁、完整 gate bytes/权限/loaded properties、intent/marker/handoff 与全部事务清单、旧 Runtime 18/18、新文件 10/10 absent、四业务容器原 ID/StartedAt/restart policy/health、应用/DB 边界及 offhost/快照是否已到达；原件或代次不明时保留事故。不根据这两种标签直接调用清理或恢复脚本；只有经独立审阅证明具体现场状态、取得限定授权后，才可按 I3 式精确撤回与归档；解除维护隔离另需授权（I5），不自动执行。
- 新增 8 个离线测试定义：实际模型 gate reload 后属性漂移、manual StopPost 非零无 writer/重载；两种部分库存、错误 marker/三身份、错误 writer digest/异常附加记录、clean exit 部分库存、管理器代次漂移、同 bytes 文件替换与 bounded journal 固定标签。不变更依赖、Runtime 17+Manifest/九 helper/三永久模板/五 bootstrap/Kit 成员、权限、合同或业务 schema。分支 `fix/runtime-r6-f2-early-stop-observation` 基于 dev@f324a05b；MCP-workspace 未执行 lint/build/test；[PR #3123](https://github.com/sanqin888/sanqinMVP/pull/3123) head `5fc9bc795a8fbebed28db7303b5b0c7fe81a907a` / [CI #7971](https://github.com/sanqin888/sanqinMVP/actions/runs/50305310824) SUCCESS（4 成功、6 按范围跳过），squash dev `36aec92bc0786f9a51c1166292c06e34c44ba552`。此批为同 owner 内部诊断改动，不批准自动安全退出；若要改变失败恢复/清理授权策略须另行说明影响、替代方案并获明确授权。
- F3 真实同版 systemd 249 scoped 实验候选见下；F1 模型 CI 成功非真实 reload 根因证明。新正式 main/双 seal/五源/Kit/RID 与独立完整 preflight、维护窗/快照/用户单次授权及 G5 继续必需；不复用历史 Attempt、不重新执行生产安装。C1/CPython/R2 暂停不取消；D4 deferred、FULL_LAB_INSTALL_PRECONDITION_WAIVED 非 PASS、restoreProven=false、PRODUCTION_NO-GO。

### 0T.4 F3 — 可丢弃 GitHub runner 的真实 systemd 249 owned reload 实验（历史本地候选，完成结果见 0T.5）

- 基于 F2 合并 `36aec92bc0786f9a51c1166292c06e34c44ba552`；历史 G3 平台 Ubuntu 22.04 x86_64 / systemd 249.11-0ubuntu3.23。GitHub 官方 [runner-images](https://github.com/actions/runner-images) 的 Ubuntu 22.04 镜像清单（20261213.390.1）列出同版本 systemd、系统 Python 3.10.12；GitHub-hosted 单 job 独立 VM 可自动丢弃，不另建 AWS Lab，不在真实生产诊断 reload。镜像标签并非固定不可变版本、22.04 有退役风险，必须在真实运行前独立核包与 PID1 manager 版本；不安装、降级或重启 manager 以人为符合版本。缺失或不符即 BLOCKED，不更改版本 guard 来制造通过。
- 独立 `.github/workflows/r6-e5-systemd249-lab.yml` 只对 dev 的同仓 PR 与实验脚本/workflow/guard tests 路径启动；contents:read、checkout 不保留凭据、8min job deadline；不修改标准 CI gate，不触发 main 发布或生产路径。普通 PR 不永久依赖可能轮换/退役的 hosted 镜像；相关 F1 owner 漂移后需重新审阅并明确触发实验。`ops/release/r6e5_systemd249_lab.py` root 入口在执行前核 runner/event/仓库/base/ref/run、隔离 Python、无凭据、无 SanQ 生产路径/主机、真实 PID1、精确包/manager/Python、root 私有 /run/systemd/system 与合成 unit 不存在。只允许 create-only 六个固定合成文件，不用生产 unit 名作为 systemctl 目标。所有命令固定参数、20s 子进程预算/64KiB stdout/stderr 观察上限；不读取业务数据、真实 GitHub/AWS 凭据或现场原件，不调用安装/恢复入口。合成 sleep 最长 600s、timer 一天，runner job 后销毁。
- 真实建立 active/running sleep service 与 timer 持有的 inactive/dead 已完成 oneshot；读取生产同样的服务属性集合并对省略的三个空 Hook 复用实际 D-Bus typed-empty proof；记录真实 stdout/sha256、执行代次、源 installer SHA256、运行 ID/attempt 与 checkout 的 PR merge SHA（不是 PR head seal）。固定临时 deny gate 的原字节写入合成 service drop-in 后执行真正 daemon-reload；核 original fragment/gate bytes、准确 loaded deny、NeedDaemonReload=no 及同代生命属性。比较旧投影与 F1 `_systemd_exec_start_after_owned_reload` 投影，要求两个 service 原始 ExecStart 历史实际变化且 F1 完整服务字段完全回到原值；实质未变化即 NOT_REPRODUCED，不视为 F1 修复的现实复现。另核真实 oneshot start 失败且原 ExecStart 未执行、真实运行 service 的静态 argv 600→601 在同代 reload 后被 F1 拒绝。仅全部通过输出 R6_E5_F3_SCOPED_LAB_PASS（productionCauseProven/completeInstallationValidated/authorizedToMutateProduction/canExecute/restoreProven 全 false）。若出现其他属性或生命周期变化亦阻断并保留日志，不在失败路径自动重跑生产或放宽规则。
- 新增四项离线 guard/parser 回归，既有 CI Release 默认/3.10 discover 自动覆盖；标准 CI 对未知 workflow 路径按既有保守 scope 运行。MCP-workspace 未执行 lint/build/test 或实际 lab；分支 `test/runtime-r6-f3-systemd249-lab` 本地待审，无新 Runtime/Kit 交付成员、协议、权限、生产源码、依赖或 schema 变化。合并前须独立阅标准 CI 与 real-systemd job 的完整原始日志/运行身份/版本/两服务对照/负例，不能只看普通 CI 全绿。F3 仅验证真实 service-property parity 原语，不使用真实 Docker/socket/backup timer、全四单元 parity、完整 bootstrap/manager/Recovery/Writer Freeze/Challenge/Offhost/G5，亦未现场证实 F2 partial StopPost journal。真实前后证据若不支持假设，继续静态/隔离排查或另行批准 VM 实验，不进入新正式窗口。
- F3 证据通过并独立复审上述未覆链路后，按 0N 已批准的完整 Lab 前置豁免（WAIVED 非 PASS）安排后续：用户晋级新 main、main CI/双 image seal、新五源/Kit/RID 与独立只读 Host Preflight → 独立维护窗授权、保护快照、原业务隔离/精确 grant 与新一次性 Attempt → 执行中只按冻结后 Challenge 创建指定快照、operator 独立见证、Offhost ACK → 核完整安装结果、G5 真实 status/证据、另行批准恢复营业。每个准入分别确认；保留历史事故/Attempt/旧保护快照，不重交、不自动回滚整机或解除隔离。F3 并不撤销或扩张既往豁免，完整生产首用依然待用户决定；D4 deferred，C1/CPython/R2 暂停，restoreProven=false、PRODUCTION-NO-GO。


### 0T.5 F4 — 最终全链路准入审计（本地文档审阅，非现场安装许可）

**基线与证据等级。** 最新合并 dev `96e382f3ff9cf7559fb8c3ca4422a1e165b0ab94`；F3 [PR #3124](https://github.com/sanqin888/sanqinMVP/pull/3124) head `b97a84b1cd7347a80d89b31706838c783789abf5`，[CI #7973](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102166) 10/10 success；[独立 real-systemd lab](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102376) job 155311001858 SUCCESS，checkout PR merge SHA `2cc641ceeed2c2c9cbc1ce4123536f15718e47d5`，installer SHA256 `b99db9a08f87f35ab12aab900a7c7e5ad25b41718d55f8339d5245b1d5f63156`。真实 Ubuntu 22.04.5 / runner image 20261213.390.1 / systemd 包与 live manager 249.11-0ubuntu3.23 / Python 3.10.12。running 和已完成 oneshot 的原 ExecStart 历史均实际 reset、静态 argv 与代次不变，旧投影不匹配、F1 精确投影完整 service digest 匹配；实际 gate 拒绝启动且主命令未执行，真实 argv drift 被拒。结果 R6_E5_F3_SCOPED_LAB_PASS（historyResetObserved=2、serviceProjectionMatched=2）。不把此结果提升为生产唯一根因、全四单元 parity、真实完整安装、F2 真实异常日志或恢复证明。F4 不改代码、不运行本地测试；此前 CI/模型回归与真实 scoped Lab 是分别的证据。MCP 17:51:47Z 只读采样：四原应用/DB healthy，Application ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8，映射端口为 loopback；Docker/MCP active，34 GiB root available、约1 GiB MemAvailable。非整套新鲜 root Host Preflight。

**全链路静态核对（源码闭环，不是实机 PASS）。**

| 阶段 | 单一 owner / 门禁 | 现状 |
| --- | --- | --- |
| 新发布/材料 | installer pack/verify/plan/retain；精确 main CI、配对 seal、原 archive、17 Runtime+Manifest、9 helper、3 dropin、5 bootstrap 源、canonical Kit/RID；仅审核允许的 Runtime 差异 | F1/F2/F3 已合并；新正式 main 尚未晋级/封签，重新核来源及完整变更 |
| 独立主机预检 | root host-preflight；三次完整 snapshot、内存 Recovery Capture、两锁/原件/源/有效配置/磁盘/Systemd/迁移/本地备份 | 历史 S 117s RC0，仅此前观测；新材料须重新跑，不产生授权 |
| 提交/任务身份 | Mac 固定 Python/SSH/hostkey/私有目标及 offhost；用户明示 START；先持久 create-only Attempt；精确两 argv grant；VM systemd 同代 run/StopPost、固定源、PID/cgroup 与双锁 | E5 真任务历史到达、失败；旧 Attempt 禁止重用 |
| 持久意图和冻结 | installer 原 owner：完整 rechecks → intent/marker → 三临时 gate load → writer/handoff 原件 → 三 writer restart=no、原 ID 逆序停止、DB 保持同代运行 → recovery retention | F1 模型及 F3 两真实服务原语 PASS；实际四单元、真实 freeze/recovery 未覆盖 |
| 冻结后快照/离机确认 | 同事务 retained recovery、Challenge 准确身份/单盘/名称；Root 仅获准当次手动创建；sanq-operator CloudShell 独立 STS/instance/snapshot 原件、时间/来源/available；Mac 独立人工批准、原件 fsync/readback/index ACK，VM 再核 | 仅源码/模型；预维护保护快照不能替代，独立见证不自动等于 AWS 机器认证或 restoreProven |
| 最小工具写入 | ACK 后固定 27 项（9 helper + 17 Runtime 文件 + Manifest；不把 bootstrap installer 装入 Runtime）；不变文件核原 identity/bytes，变更按序 stage/rename/readback/fsync；Manifest 最后；三永久 gate 替换、daemon-reload、原比较与实际 gate API | 完整模型含异常/漂移/短写/超时；现场未到达，非业务发布/迁移 |
| 原应用恢复 | 原三个 writer ID 启动、核新启动代次/原 image/config、DB 不换代、6 readiness（3 local+3 public），逐一恢复原 restart policies；durable preclear completion、marker 最后清、clean StopPost 同代检查 | 仅模型；原应用会重新启动，不等于后续候选镜像被部署 |
| 独立结果/G5 | Mac 同源/RID status/evidence，核 manager、同 invocation 七项原件和原件索引、当前 Runtime 27项/永久 gate/权限/容器/DB/readiness、双锁与 maintenance；G5 独立真实 plan/show/status/logs/TTY | 未执行；预清 marker receipt、unit not-found、SSH RC0、read-only evidence false 位均不能单项证明成功 |

**关键剩余风险与准入决策。**

1. **初始阶段时间预算（可用性风险，未证明必失败）。** `install_minimal_executor.py` 921/1000/1003/1104/1114/1124/1137、3179/3190：独立预检运行3次完整 snapshot；正式路径在完整 writer freeze 前运行7次（2 初始、2 intent、2 gate 前后、1 writer capture），共享初始300s deadline，随后仍须在同预算完成 freeze/recovery retention，直到 review_snapshot.fresh_context（1234–1236）才有新300s。R6-I 的117s/3轮（复用不可变 Blob）不能线性外推；现场旧 E5 约3分钟已进入 gate 拒绝；动态 GitHub、Systemd、Docker、磁盘/备份及 recovery 仍真实检查。未证明剩余四轮、停机与 retention 有充分余量；每个后置阶段的300s（含27项写入、handover、原应用启动、policy/completion）亦只是预算而非真实性能证明。建议晋级前做一次聚焦同 owner 的容量/阶段计时审查（不重做完整 Lab），先利用既有测试/原 stage 计数与新鲜只读的时间分布，针对真实300s 首段与后置写入模型建立余量。若确需拆分/调整 deadline，明确失败窗口和替代方案、取得独立授权再实施；不直接放宽、取消复核或在生产为计时启动事务。若操作者明确接受现有预算可用性风险，仍须新正式预检与全部现场准入，不把风险接受写成性能 PASS。
2. **业务外围隔离为硬性现场门禁。** 既有 Nginx 32/32 Origin/PUBLIC 与 Clover 暂停只证明当时入站矩阵；API 中 OrderLifecycleOutboxProcessor 等在 bootstrap 即 poll（另有 scheduled order、delivery、accounting canonical posting、Clover reconcile、data retention、payment-benefits recovery），Uber worker 启动显式要求 UBER_EATS_WORKER_ENABLED=true，worker adapter onModuleInit schedule(0)。当前 dev 源码证明独立入站不是后台停写的充分条件；实际运行 old App 源码/当前队列与控制状态重核。必须在 START 前以受审原应用/provider 管理/只读队列计数、租约和 pending/unknown/重试、定时任务边界证明确实无待处理或可业务安全控制的写入，保持到 G5 和独立开放授权；涵盖 POS/Admin、Clover/Uber、外部回调、其他本地 writer 与直连/隧道。可预审经批准的必要后台行为，不能以无 HTTP 请求宣称全库只读；不能证明时 NO-GO。不得临时改变 .env/Compose、禁用 worker 使 readiness 失真，或在安装开始后改变 captured baseline。原备份 service idle 且窗口避开 backup timer 08:30Z/其他宿主任务，若会重叠则事先另审精准暂停与恢复、重新捕获 baseline；不可等 marker 清除后任其意外启动。旧窗口 Google Drive 403 额外读取豁免不自动扩展新一轮；重核本地新鲜备份与远端内容，若仍不可用须新一轮明确风险决策。pre-maintenance snapshot available 不等于冻结后快照或 restore。
3. **窗口语义/截止。** 原手动证据约束 window start/end（至多1h）以及 challenge 准备后1800s，真实过期/错配拒绝；Mac evidence reply 后 peer 的 phase deadline、VM 多段工作及 systemd Start7200s / StopPost900s / client10000s 属不同技术预算。声明的1h 不是成功安装全部动作的强制墙钟截止，也不是自动取消/恢复营业许可。实际预留充分非营业窗口、独立救援和持久在线观测；到时间仍 active/unknown 保持业务隔离、只读核查，经独立决策事故安全退出，不强杀/重提交。如用户要求1h 内所有动作必须停止，需先独立设计 VM 权威截止/安全失败语义，不临时修改 Mac 超时。
4. **G5 有真实副作用及明确期望。** `collect_deployment_plan.collect` 310–365 / CLI 520–568 的 prepare --save（Mac plan）核 exact candidate main lineage/双 seal/原 installed Runtime pin、应用与历史；默认按 digest docker pull、运行无网络 read-only/无业务挂载的临时 SQL inventory probe、保存私有 immutable plan；不是业务应用更新/迁移，却包含本地镜像、探针及 plan 持久化，须明确授权并预留容量/时间/配额。可选经审核的本轮正式 S 为真实目标：必须满足原 App→S main lineage、17份固定 Runtime bytes 相等及真实 seals，不自动发现/替换目标或伪造 plan。其 readiness script 仅检查三个 local + 三 public allowlisted URL/原迁移 status，不必打开交易入口。G5 的真实新候选 plan 尚未 apply 时，正常 `release_task.status` 预期 RELEASE_INCOMPLETE（现役 current 仍原旧 App，候选未运行）、NO_RECORDED_MAINTENANCE、无新 apply unit、canExecute=false/operationSuccessProven=false；不是 TARGET_RUNNING_OBSERVED，更不能为获得该标签执行 apply/rollback。核 real plan ID、原件、status/show-plan、same plan logs（无任务日志可解释）、密码 sudo/固定 SSH 与正常/失败 TTY 返回。异常/身份不符/未知保持阻断；prepare 与后续开放分别授权。

**新的正式窗口顺序（当前仅审阅）。** (a) 完成上述预算风险处置/明确接受及旧窗口首页308跟随、人工作业回执；用户审阅本支文档、PR/dev CI，用户才决定晋级新 main，独立核精确正式 CI 和 publish 双 seal，核 F1/F2/F3 来源与 Runtime 差异；(b) 新五源/Kit/RID/Attempt（未消耗）/offhost 空且私有、独立原件与新 VM retain；经限定落盘授权，不覆盖历史 S/RID/事故；新鲜全 root 只读 Host Preflight 达到最终观察并记录时间/配额；(c) 在非营业窗口独立核保护快照、backup、救援、旧容器/App/Runtime、namespace、两锁、精确 unit 无本轮活动，F3 真实版本匹配；审定外围/后台/定时控制后执行经授权的隔离及 exact grant，重验 Origin+public 32/32/日志、loopback readiness、Mac/VM final admission；(d) 另获用户单次新身份 submit 与本轮 Root challenge snapshot 权限，只提交一次；真实 live 协议只按本轮 Challenge 创建快照/独立 sanq-operator 见证/ACK；(e) 若 success，按同代证据与27项、guards、原应用及 DB 检查，撤销仅本轮临时 grant，保持业务隔离，经另批批准 G5 真实 plan/status/show/logs；(f) 独立批准解除已审隔离、恢复 timers/provider、公开和业务实测。若任一阶段 FAILED/BLOCKED/UNKNOWN，保留原时间/身份/原件，先核 PID、双锁、marker、完整库存、工具字节和容器状态；F2 标签不是清理权限，末期 marker 缺失也非成功；不同失败阶段不得直接复用 I3（写入后风险不同），不得重交、强杀、自动恢复整机或提前营业。 

**结论：F4_SOURCE_CHAIN_AUDITED / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO。** 暂未发现必须立即改动的确定性源码新缺陷；关键是实际初段/后段预算余量、G5 副作用和外围业务控制的明确现场证据。完整 Lab 前置仍 WAIVED（非 PASS），不重新强制完整 Lab；G5、D4、restoreProven 仍未验，C1/CPython/R2 暂停。没有执行新主线晋级、生产写入、快照、安装或 G5；本批只更新审计文档、等待用户本地审阅和远端授权。


### 0T.6 F5 — 首装全阶段时间预算与容量审查（本地测试候选）

**基线。** F4 [PR #3125](https://github.com/sanqin888/sanqinMVP/pull/3125) head `77b1c709f001873098a3c0366b4b8ae574b47643`，[CI #7975](https://github.com/sanqin888/sanqinMVP/actions/runs/50356309528) SUCCESS（scope 1 成功、9 按纯文档范围跳过），squash dev `88e64096a7b7d17098c1ba9a80990c5fcfa348bd`。新支 audit/runtime-r6-f5-stage-budget 基于该 dev，复阅 AGENTS/标准 CI release offline 双解释器、F4 与现 owner/测试。未改变生产代码、时间限额、来源、权限或任何复核合同；新增三项现有完整 manual owned fixture 的容量/边界模型定义，未运行。以下为源码推导和明确假设，非现场性能证明。

#### F5.1 初始 300 秒预算和后置阶段

- `install_minimal_executor.py` 875–1495：独立预检3次完整 snapshot，正式7次（2初始、2 intent、2 临时 gate、1 writer 保存后；对应 1000/1003/1104 两次/1114/1124/1137）。每次迁移 inventory 2次 fresh；实际14轮读取，Blob cache 只复用认证不可变内容。初始相同 deadline 还涵盖 recovery capture、所有 gate/writer/manager/source check、6个 writer 动作、14次 freeze observe（首尾2+6×2）、2次 freeze full context，及 recovery retention 前后2次 frozen_recheck、archive/receipt 写入与 package scope 审阅。直到首次 review_snapshot.fresh_context 才 reset。
- 历史实测独立3轮117s含网络及缓存；旧 E5 在约3分钟进入临时门禁错误，尚未第7轮及冻结（非准确逐阶段耗时）。若7轮平均43s，仅此项301s；若平均39s，7轮273s，但 117/3 不是正式实际测得单轮，冷 cache、动态来源、主机、恢复、少量代次成本非线性。未发现真实全初段余量证据，不能以3轮通过代替7轮。
- Challenge reply / index ACK 各 VM 1800s 协议等待（保持人工窗口及客户端独立约束）；review_snapshot 在 completion 外共有13次 fresh_context 各300s，其中有明确阶段 reset 的完整 frozen/source/recovery 背景复核；另有初始、工具、gate handover/API、application、policy、completion 各300s。独立局部上限简单相加甚至超过 systemd Start7200s（不是可分配的总时长），Mac/VM 观测与人为窗口也不同。不得将每段上限视为总预算承诺；任何新时间合同必须在固定全任务 Start7200/StopPost900/client10000、协议及用户窗口约束下设计，保留事故处置和 StopPost 独立空间。
- 永久 gate handover/API：两变更、一不变，不计 API 的 `write_context` 次数为 1 + 2×4 + 1×3 + 1 reload 后 = 13，随后独立 fresh_context 再进入 gate API 2次 context；后续原三 writer start、health 等待与6 readiness 至少23次 write_context（1+3×2+1+2+6×2+1），restore policy 与6 readiness 20次（1+3×2+6×2+1）；实际健康轮询增加次数，恢复后的应用 binding 复核更重。completion 独立300s包住5次 fresh_context（准备前/后2+marker clear 前/期间/后3），另含 receipt、marker unlink/fsync 及所有 ownership。每段都是局部预算，不保证现役机实际余量。
- **时间门禁的边界不一致（源码确认，不宣称已现场发生）。** 3104–3365 的 task_check 每次以独立 now+30s 查 manager，check_owned 前后各调用一次；它不是当前阶段 remaining 的 min-bound。6200后工具 primitive 多数明确核 per-op deadline，但 3190 后 marker、1114 后 gate 等持久动作之前存在局部独立 manager 检查，未在每个不可逆动作前统一直接核当前阶段 deadline；工具末尾 outer write_context/进度校验后 fresh_context 也可直接 reset，而最后一次 ownership 检查可能使旧阶段超过预算。当前是 bounded observations + finite systemd/SSH 总时限，不是每个阶段 hard wall；不是权限漂移或证据校验已被绕过。新预算设计应明确 old deadline 到期后不允许启动**正常** mutation/新阶段，规定用户等待后的有意恢复复核；Containment 和 StopPost 用独立预算、不依赖过期正常预算或在线成功条件。

#### F5.2 最大容量热点：TOOL_WRITE

源 L1345–1376、6292–6339、6374–6485：九 helper create、17 Runtime 文件中至多两个 replace、Manifest replace；共27项，正常实际改变10–12项，15–17个 unchanged verify。全阶段开始1次 context，每项 unchanged 内2次+外1次，changed 内3次+外1次。因此完整成功路径 `1 + 3×27 + changed = 92–94` 次 write_context，非仅27次写入。共享一个300s，平均每次只有 3.26–3.19s 的全部开销额度（尚未扣除写/fsync 等）。

| 成本来源（仅 TOOL_WRITE 完整成功路径） | 每上下文 | 总量（92–94） |
| --- | ---: | ---: |
| check_owned（含原件/私有事务校验） | 5 | 460–470 |
| task_check / manager context（check_owned 前后） | 10 | 920–940 |
| 原4容器/engine/volume/inventory Docker CLI | 7 | 644–658 |
| storage 原件（lsblk×2、DB storage SQL×2）+ history SQL | 5 | 460–470 |
| 临时 gate 的3单元+4单元 manager show（属性完整最低） | 7 | 644–658 |
| 本地 backup 最新原件 hash+gzip 全读 | 1 | 92–94 |
| Runtime 工具全集及 pending、原配置、原 Recovery/retention 原件重读核 | ≥1 | ≥92–94 |

完整属性模型每次至少29个外部命令（10任务 manager show + 7 host show + 12 Docker/storage/history），至少2668–2726个；若沿历史 Jammy 249 task 5项省略（由 typed-empty GetUnit+5 get-property+同 show readback 证明，8命令/完整 task context），以及 host 两服务各两空 Hook 省略（owned ExecStartPre 非空），则模型为80个 task、23个 host、12个 Docker/storage/history，共115个/上下文、10580–10810个外部命令。live 当前属性形态可能不同；无需实际省略仍有最低成本。R5-C1 true empty-role ENTER→材料阻断约52ms 含 manager，不是独立真实 per-context benchmark；只作数量级参考：920–940次乘52ms约48–49s，尚未计 host/Docker/SQL、源 FD、Recovery/retention 等。2026-12-17 DB 备份4,433,328字节仅一遍 logical compressed hash；重复92–94遍合计约408–417MB，再读 gzip 解压及相关文件；缓存不能省略当前完整字节核。不能把历史网络比例外推成这些本地工作可忽略。

- 只计统一 context cost 的假设：3.0s/次 → 276–282s（余18–24s，未计其他），3.5s/次 → 322–329s（必超300）。这不是实际生产延时；揭示设计对微小延迟敏感，尤其在写了部分新工具、历史 I3 撤回不再适用的高风险阶段。
- 新增现有 `test_installation_manual_task.py::ManualOwnedFlowTests` 三个模型：真实完整7轮中每轮模拟43s，预期第7轮超300且有 intent/marker/writers 但 handoff/stop/工具未达；完整手动 owner 的 tool stage 严格记录27项、变化数、92–94次、10×context 代次检查、同一个 deadline，模拟3.0s/上下文完成，3.5s 超时保留真实临时目录原件/marker、无新启动或 completion，DB 原态。仅工具阶段 synthetic monotonic；其他工作成本为0且全外部命令模型；非 wallclock benchmark/真实 root/Docker/AWS，模型结果待 CI。拒绝/原件保留/assert 不取消 gate、复核或重交。标准 CI Release default 和3.10 discover 现有纳管，无新 workflow 或交付件。

#### F5.3 处置建议（需用户独立授权，不在本批改 deadline）

**推荐先 F6 实施有界预算一致性修复，而非照旧再消耗一次生产 Attempt。** 两备选：

- A（推荐）：正式安装初段改为独立全链600s（独立只读预检仍300s），工具阶段改为独立900s（初始建议值，不是实测证明）；保留正式每项核验、不缓存动态状态、不缩小原件读取范围。工具每项仍由原最多300s leaf deadline 限制且不得超过固定 tool stage 剩余；所有 nested source/host/manager/check_owned 应显式 floor/min 到当前 normal stage 与全任务剩余，不能让新 per-file/per-check reset 变成无限延时。完成某阶段需在其 deadline 内完成最终复核；在下一有效阶段创建新 budget，不用新时间接受迟到结果。对协议合法等待、普通阶段、首次/末次 manager 和独立 containment/StopPost 分开处理；不自动追加 API 重试、放宽 quota/时间/冻结条件或改 Start7200/Stop900/client10000/1800 或1h 人工见证合同。必要的固定 checkpoint 可附单调 elapsed/阶段余量与进度计数的受限诊断（不输出原件或新许可），模型覆盖近边界、部分 tool 写/未知、manager 超界与晚失败；保留既有 F1/F2/所有负例。若全任务实际余量不足，不开始后续正常阶段；冻结后超时 HOLD 并按原事故规则，不自动重提或整机恢复。
- B：不改预算，接受 300s 下部分工具写入后失败/后续人工事故处置风险。只读原 VM 定时采样可帮助估计 host/systemd/Docker/DB/gzip，但不运行真实 task、签入/冻结/写工具，不能证明含920–940次真实 manager 及 Recovery 读回的阶段余量，因此不推荐作为单独通过依据。延长预算也不等于获得实际性能证明；需要新正式材料/独立观察及现场证据。两方案均不重新建设完整 Lab（既往前置 WAIVED 非 PASS）。

**F5 状态：SOURCE_CAPACITY_AUDITED / MODEL_REGRESSION_LOCAL_REVIEW / PRODUCTION_NO-GO。** 现有合同尚未改动，风险不是已发生的 tool 超时；三模型未运行、无新远端提交/生产动作。待用户审阅/授权 F5 远端 CI；是否改变原时间合同须明确批准，F6 不自动开始。所有 F4 现场业务隔离、精确材料/保护快照/单次授权、G5、D4 deferred/restoreProven=false 不变。

### 0T.7 F6 — 正常阶段/单项/总任务有界预算一致性（历史本地候选，实际远端完成见 0T.8）

- F5 [PR #3126](https://github.com/sanqin888/sanqinMVP/pull/3126) head `735f8a42d183570d4e4022a7e8de0b47f885d41c` / [CI #7977](https://github.com/sanqin888/sanqinMVP/actions/runs/50362504365) SUCCESS（4 成功、6 按范围跳过；Mac 3.14.10、Release 默认及 3.10、Runtime、C1 离线均成功），squash dev `2936eaa1085cbd6465fcbe25b341adf2daf2ce58`。 上节为历史 F5 模型；基于合并后的 dev 建立 `fix/runtime-r6-f6-stage-deadlines`，用户明确授权方案 A。用户批准 F6 方案 A：正式初段600s、独立只读预检300s不变；工具阶段固定900s（含目录、初末及外层复核），每项最多300s且不超过阶段余量。正常任务入口共享7200s上限，manager 子预算最多30s，源读取/主机命令/正常持久化边界与阶段统一，阶段切换拒绝迟到结果；两次人工等待各1800s上限并受总余量约束，完成阶段及最终身份检查不接受逾期成功。原 systemd Start7200/StopPost900、Mac client10000、人工批准窗口、全部复核、独立 containment/StopPost 与一次性授权不变。正常阶段受限 journal `SANQ_INSTALL_BUDGET` 固定标签/elapsedMs/remainingMs，工具9/18/27进度，仅诊断。已开始的同步文件系统调用可能延迟完成；不当作撤销，保留部分/未知原件并拒绝下一正常操作，不自动重试。
- 初段600s自完整 owned observer 入口起算，保持七次完整上下文及原审批、intent、三临时 gates、writer/handoff、freeze/recovery 校验。7200s自 Python run adapter 入口计时（不是测量 PID1 activation timestamp），含初末 manager、target frame 及所有阶段；PID1 既有硬上限继续独立生效。30s target frame 回调与返回验证也共享其窗口。未增加源请求或 API 重试，不缓存任何动态状态。
- 原前置完整工具计划与复核各按既有正常阶段执行；正式工具阶段自打开工具目录前开始固定900s，27项每项上限300s并含该项内/外复核，最后一项完成后最终清单及退出阶段前的复核不得借下一阶段预算补时；后续 handover、gate API、应用启动、policy 恢复沿既有300s阶段，最终 completion 的多次复核与持久化及 marker 清除共享同一300s，不因重新检查而延长。两次人工协议等待最多1800s且不超过总余量，迟到回复不授予后续预算；合法 UTC 见证/窗口/快照身份条件保持。
- 正常 owned scope 的 ContextVar 仅持有当前 deadline 读取函数，不构成 permit，无新全局授权；持久原件 create/write、gate、发布/marker 删除前检查有效时间，离开 scope 时清除。已经发起的同步文件系统 syscall 或 fsync 不保证可抢占；其未知效果保留，下一操作 fail closed。失败 containment 与 StopPost 必须保持独立既有预算及证据、双锁/同代、非零/保持冻结规则；不用逾期正常预算阻止其安全动作，不自动补写/回退/恢复。
- 回归定义：初段7轮43s可完成、7轮86s超600拒绝；初段 manager 迟到前不得产生 intent；工具8s/完整模型上下文通过、10s超900；单成员301s即使有阶段余额也拒绝；27项完成后的清单迟到不能 handover；人工回复逾期及总剩余截断；completion 超期不得继续写记录或清除 marker；run 整体逾期不返回成功；固定诊断消息/未知输入/传输不可用反例。完整模型保持原92–94上下文与同代复核计数断言；所有模拟值不是生产 benchmark。独立只读预检恰至300s仍拒绝且无事务写入。涉及 `install_minimal_executor.py`、`test_installation_manual_task.py`、`test_installation_task_entry.py`、`test_installation_diagnostics.py`、`test_installation_storage_recovery_binding.py` 与四份文档，既有 CI 纳管。
- 本地分支 `fix/runtime-r6-f6-stage-deadlines`；容量模型非实测，新增近边界、单项与总预算、晚复核、completion、独立清理与定长诊断的离线回归，未运行本地 lint/build/test 或 CI。无新依赖、跨上下文边、SCC、业务 schema、CLI、持久原件字段、权限、协议、CI workflow 或交付成员；NO MIGRATION REQUIRED。F6_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO；完整 Lab WAIVED 非 PASS，G5/D4/restore 未验证，历史 Attempt 不复用。 CI 全绿与合并后再开展 F7 正式材料晋级前审查；新 main/双 seal/五源/Kit/RID、独立完整 Host Preflight、业务后台/外围隔离、保护快照、精确 grants 和新 Attempt 单次授权、Challenge/ACK、G5 与解除隔离的独立准入保持。禁止自动重新提交或恢复整机。

### 0T.8 F7 — 正式首装材料晋级前收口审查（本地待审，非晋级/安装授权）

**F6 已合并 dev；F7_LOCAL_REVIEW / F6_MERGED_DEV_CI_VERIFIED / PROMOTION_AUTH_PENDING / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO。** 2026-12-18 UTC 在隔离 MCP-workspace 中完成本批审阅；分支 `docs/runtime-r6-f7-first-install-promotion-audit` 自最新 `origin/dev@b9f6d2923e72ac97ea9b877c53785bdae507ee17` 开立，仅改中文文档。已审 AGENTS §4、标准 CI、change_scope、publish-images、F3 独立 workflow、安装合同、计划/依赖图/worklog、0T/0N 与 G5；无本地 lint/build/test、无生产写入、无 F7 提交/推送。以下区分 GitHub 实际证据、源码静态审阅、历史操作者回执与尚需现场新鲜验收。

#### F7.1 实际远端与解释器证据

| 阶段 | 最终 head / PR | 实际 CI / squash dev |
| --- | --- | --- |
| F1 owned reload 比较 | [#3122](https://github.com/sanqin888/sanqinMVP/pull/3122) `59894207e04cc863f8d5a7e02785e33ffc39e4ff` | [#7969](https://github.com/sanqin888/sanqinMVP/actions/runs/50291911183) SUCCESS / `f324a05b31cecf88b48d838a249018a0344ef2ea` |
| F2 partial StopPost 分类 | [#3123](https://github.com/sanqin888/sanqinMVP/pull/3123) `5fc9bc795a8fbebed28db7303b5b0c7fe81a907a` | [#7971](https://github.com/sanqin888/sanqinMVP/actions/runs/50305310824) SUCCESS / `36aec92bc0786f9a51c1166292c06e34c44ba552` |
| F3 真实 scoped 原语 | [#3124](https://github.com/sanqin888/sanqinMVP/pull/3124) `b97a84b1cd7347a80d89b31706838c783789abf5` | [#7973](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102166) 10/10 SUCCESS + [real-systemd](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102376) SUCCESS / `96e382f3ff9cf7559fb8c3ca4422a1e165b0ab94` |
| F4 静态全链路 | [#3125](https://github.com/sanqin888/sanqinMVP/pull/3125) `77b1c709f001873098a3c0366b4b8ae574b47643` | [#7975](https://github.com/sanqin888/sanqinMVP/actions/runs/50356309528) scope SUCCESS，9 按纯文档跳过 / `88e64096a7b7d17098c1ba9a80990c5fcfa348bd` |
| F5 容量模型 | [#3126](https://github.com/sanqin888/sanqinMVP/pull/3126) `735f8a42d183570d4e4022a7e8de0b47f885d41c` | [#7977](https://github.com/sanqin888/sanqinMVP/actions/runs/50362504365) SUCCESS / `2936eaa1085cbd6465fcbe25b341adf2daf2ce58` |
| F6 时间合同 | [#3127](https://github.com/sanqin888/sanqinMVP/pull/3127) `ffccd7aee24758064ecc39fbedc13c247f54b53a` | [#7979](https://github.com/sanqin888/sanqinMVP/actions/runs/50377340772) 4 SUCCESS、6 范围跳过；合并 `b9f6d2923e72ac97ea9b877c53785bdae507ee17` |

F7 重新读取上述各 PR 实际 head Actions，而非仅抄日志。F6 最终 PR head 未变化，CI #7979 attempt 1 于 20:40:32Z success；ci-change-scope、ops-checks、api-checks、build-test (api) 均成功，六未选业务 lanes skipped，aggregate 明确 require selected prerequisites，非绕 gate；同一已授权 PR squash merge 成功，无失败修复。合并后的独立 dev push [#7980](https://github.com/sanqin888/sanqinMVP/actions/runs/50384251248) 首次观察仍运行，不用 PR CI 冒充该 push 通过。

实际读取 F6 ops-checks job 155419931617 日志：Mac 3.14.10 Linux offline 262 tests OK；标准 runner `python3` Release 全套 **1928 tests / 925.242s OK**；明确 setup 并版本检查的 CPython **3.10.22** Release 全套 **1928 tests / 1270.733s OK**；Runtime 默认 1086 tests OK、精确 C1 3.12.15 回归 412 tests OK。默认 runner Release 步未独立打印精确 patch 版本，不将 Mac 3.14.10 误当默认解释器。模型的时钟/文件/Docker/manager 模拟不能充当现场容量计时；CI 作业运行时间也不是生产 27 成员耗时。

F3 real-systemd job 155311001858 实际日志独立重核：run 50346102376 attempt1、checkout `2cc641ceeed2c2c9cbc1ce4123536f15718e47d5`、installer SHA256 `b99db9a08f87f35ab12aab900a7c7e5ad25b41718d55f8339d5245b1d5f63156`、systemd 249.11-0ubuntu3.23、Python 3.10.12；`R6_E5_F3_SCOPED_LAB_PASS`、historyResetObserved=2、serviceProjectionMatched=2，productionCauseProven/completeInstallationValidated/restoreProven/authorizedToMutateProduction/canExecute=false。F6 diff 聚焦预算、调用前后检查与原件写入边界，未修改 F1 精确历史投影函数；F3 是历史真实原语、非 F6 最终源码真实整链重跑。独立 workflow 按路径仅触发 F3 实验，不将 F6 未触发该 workflow 说成 fresh real-lab PASS；若今后修改相关比较/实验范围须重审/必要时独立触发。

#### F7.2 当前精确分叉、固定成员及材料边界

GitHub compare 双向：main `d3acff2389f0804d3c5effd40ea2dd6405011a64`，dev `b9f6d2923e72ac97ea9b877c53785bdae507ee17`，共同祖先 `ecbdc93573d56bcf0fb2c3f3520b1c81a7c94fe1`；diverged dev ahead=6/behind=1，反向 ahead=1/behind=6 且 main 独有提交无增量文件。dev 侧 18 个文件：1 独立 lab workflow、5 文档、installer、lab 脚本及10测试（准确 compare 文件列表）；无 app、Prisma schema、migration、依赖清单、Compose、发布 workflow 或固定 Runtime 成员变化；晋级须重核实际最终差异/lineage，禁止 force、以旧 main 或 dev SHA 自称新正式 S。旧 main 的 CI #7968 run 50140103973 / publish #22 run 50148834768 及两个 commit statuses 均成功：archive SHA256 `a9ee763c585e852de3a9e321d5dd6c1f84929f948bebaf6bdb92373814b05b2e`；仅旧 S 历史证据，绝不套用于新 S。新 S 尚不存在。

固定源码互核（`install_minimal_executor.py` RUNTIME_MEMBERS/HELPERS/SOURCES/CONTENT_PATHS、build_bundle.SOURCE_FILES、review_transition、B1-S3）：
- 独立五 bootstrap：install_minimal_executor.py、release_contract.py、build_bundle.py、versioned_release_contract.py、runtime_trust.py；准确来源独立核验，root 私有 0700/0600 单链接、固定系统 CPython -I -S -B 与 FD，禁止从待验 kit 运行代码。dev installer Git blob `38fa2a33a261f08cf6d088569e8574807c4a552f`（Git SHA1，不是 artifact SHA256）。
- 17 Runtime 来源与生成 canonical runtime-release.json（18）；九 helper：deployment_plan、deployment_plan_store、collect_deployment_plan、release_job、maintenance_guard、migration_container、start_candidates、finalize_candidates、release_task（固定 ops/release/*.py）；三永久模板：docker.service、docker.socket、sanq-backup.service。27 项实际工具集合=17+Manifest+9，bootstrap 入口不安装到 Runtime。32 kit=原 archive 1+源码 27（17+9+bootstrap入口1）+drop-in 3+delivery.json 1。scoped lab 与测试不是交付成员。
- 对历史安装来源 `a84b72007e6b4e82c981101e56c897355757c0ff` 与准确 dev **逐一独立 GitHub fetch 17×2 blob**，避免旧源→dev 423 commits 的 compare 300 文件截断。15/17 相等：docker-compose.yml、四 backup 文件（backup-db.sh、sanq-backup-protected-nginx、sanq-backup.service、sanq-backup.sudoers）、ops/runtime 九文件（build_bundle.py、audit_compose_cutover.py、audit_release_provenance.py、inspect_layout.py、stage_bundle.py、runtime_trust.py、versioned_release_contract.py、plan_versioned_install.py、runtime-layout.v1.json）及 verify-runtime-readiness.sh。仅如下两成员不同，符合 ALLOWED_CHANGES：
  - ops/release/deploy_release.py：`5e15be3a2bc9aafc68acf50d5ee3128114449973` → `dfa37d9c24521b657a1491dc0ee00dbaf8ee3edc`。
  - ops/release/release_contract.py：`3b5c2e35dd316207533c23e7604c09c069ccfa28` → `3ce3a0a5889ed94d08dbb3e64eaaa741d1ad6759`。
- 这是仓库固定成员对象比较，不是现场 18/18 或真实新 archive/kit 验证。0T.1 I3 原 18/18 & 10 absent 是历史回执；旧原 archive 已知 SHA256 `8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84`，保存原件/独立认证，勿等 2027-01-06 原 Actions 到期。新正式新 S 的一切原件、Manifest、archive seal、pack/verify/plan、材料保留/RID 尚未形成；任何非允许差异 NEEDS_PLATFORM_REVIEW，不能放宽。

#### F7.3 新鲜生产只读采样及时间合同

2026-12-18 20:42:24Z MCP system/status、Docker compose ps 含 stopped：api/web/ubereats-worker/db 四容器均 healthy、运行约6天、映射均 loopback；Application 源为 `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8`，DB postgres:15-alpine；Docker service、MCP tunnel active；根盘58GiB，余34GiB（42% used）；内存1.9GiB、available约1.0GiB，swap已用626MiB；load .26/.39/.36。独立只读 _prisma_migrations 计数 applied=204、rolled_back=1、unresolved=0。MCP git_status 为 GitHub main+部署镜像观察、非现场 Runtime Git 工作树。以上样本不是完整 Host Preflight、备份恢复证明、后台排空、锁/marker/grants/私有原件或健康业务验收；均须新轮 root/操作者证据，不读取凭据或私有文件、不写生产。本历史 E5 的首页308跟随及人工业务回执仍待独立补证。

F6 生效于合并源码：正式初段600s（独立只读300s）、工具固定900s含目录/外层/终末，每项最多300且不超过余量；其他正常阶段300s、manager最多30s、两人工协议等待各≤1800s并受同一 run 7200s 剩余约束；run adapter 入口计时，systemd Start7200/StopPost900、Mac10000 独立不变。当前正常 ContextVar 只限已有 owner，next_phase 先核旧 deadline 再 min 全任务期限；工具 leaf 最终 outer recheck 后恢复 stage deadline，完整末尾再转阶段；completion/marker unlink/return identity 检查不接受逾期成功。独立 containment 与 StopPost 不继承过期正常预算；已发起同步 write/fsync/unlink 不可保证硬抢占，其部分/未知效果要保留。固定 SANQ_INSTALL_BUDGET 仅诊断，不能授予操作权。初段七轮43/86s、工具92–94 contexts 的8/10s、单项301s、晚阶段/总期限负例由 CI 两解释器模型验证；无真实生产七轮+freeze/recovery 或工具全部真实复核容量。900s/92–94 仅约9.6–9.8s/context 的理论上界（扣除其他操作前），不是安全余量承诺；历史117s/三轮独立预检不代表完整七轮、也不证明 F6 新正式预检。保持所有复核和已批准时间合同，不将1h人工声明解释为整链硬截止；真实容量风险仍需用户确认和逐阶段记录。未在本批静态限定范围发现需立即扩大修复范围的确定性新缺陷；不声称穷尽全部环境或失败路径。

#### F7.4 晋级、正式材料和现场剩余门禁（顺序，逐项独立授权）

1. **本地审阅 → 用户授权 F7 PR/dev CI → 用户独立晋级 main。** 对最终 dev/实际 main 分叉、工作区、所有变更与最终 dev push 再核，未通过不晋级。change_scope.py 明确 main push 全 lanes；publish-images 仅同仓 main push CI success 触发，核精确新 S 的完整 CI 及 publish 两镜像 immutable tag/digest、proof artifact、独立 runtime archive digest status 和 paired-image status SUCCESS，保存原件，不能复用旧 seal、PR CI、dev push 或拼接异 SHA。仅发布代码/镜像材料，不等于应用部署。
2. **新五源/原件 → 惰性 Kit → 新 RID → 独立 full Host Preflight。** 准备新 S 原归档与旧已封签 archive、独立五源直接 Git blob/原字节、Mac 固定解释器/hostkey、kit pack/verify/plan，逐成员重新核对、独立保管；新的 root bootstrap/retain 另批授权、create-only、核准确 RID/readback，不覆盖历史事故/材料/Attempt。涉及生产落盘须在该批已审保护措施下执行。新鲜独立 host-preflight 真实全三轮及最终复核 RC0、READONLY_HOST_PREFLIGHT_OBSERVED，所有授权位 false、记录时间/API ≥3000、双锁/marker/namespace、17+Manifest、配置、迁移、容器/盘、前置、备份、有效配置及宿主 Systemd；失败或任何身份/容量异常不进入提交。不得用旧117s或 MCP status 代替。
3. **独立维护准入。** 非营业窗口、实时 backup≤26h、归档/远端内容和独立恢复/救援；旧 Google Drive 403 额外读豁免不自动延续。新保护快照由另授权执行并独立核 available/时间/单盘/真实来源，不替代冻结后 Challenge。新鲜四容器 ID/StartedAt/策略/原 App+Runtime bytes、锁/marker/历史 retention、无其他活动、精准 grant、备份/定时/APT 冲突/权限。原 Nginx Origin+PUBLIC 32/32 与 Clover/Uber/POS/Admin、provider callback/直连/隧道/订单队列、reconcile/outbox/scheduled/payment/accounting/retention 等后台写入要有独立受审控制、实际排空/租约与未知重试证据，在 installer 启原应用、恢复 restart policy、清 marker 后仍持续至 G5/独立恢复批准；仅503/UI/无请求不充分。无法证明且无经审安全替代即 NO-GO；不得擅改 .env/Compose 或放宽 readiness。备份 timer/宿主任务窗口前重核。
4. **另获精确一次 Submit 和 AWS 本轮创建授权。** 新 S、Kit、RID、Mac Attempt create-only/offhost 空及私有、固定 SSH+TTY，精确两 submit/evidence argv grants（非全量免密）。单次 START 后不重交，无论超时/断线；历史 R4/R5/E5 Attempt 全保留。原双锁、同代 manager/source、intent/marker、三临时 gates、writer/handoff、原ID冻结/Recovery retention 与 DB 保持。仅在准确新冻结后 Challenge 下创建指定快照；独立 sanq-operator CloudShell STS/instance/snapshot read-only 见证核真实身份/时间/单盘/available，Mac 独立批准并 fsync/readback/index ACK，VM 复核。预保护点或旧 Root 例外无替代效力。
5. **完成证据 → G5 → 独立复业。** 同代 manager/clean StopPost 与原件检查、27工具/三永久 gates/原App和DB、policy、readiness、锁/marker及离机证据，按批准撤回仅本轮 grant；preclear completion/marker absent/systemctl RC0 不单独证明成功。保持独立业务控制。另批真实 G5 plan（prepare --save 会按 digest pull、无网络只读 SQL inventory probe 与持久 plan）准确目标 S、实际 plan ID、密码 sudo/固定 SSH status/show-plan/logs/TTY，未 apply 时 RELEASE_INCOMPLETE / NO_RECORDED_MAINTENANCE/canExecute=false 是可解释预期；禁止为获得成功标签 apply/rollback/migrate 或伪造。异常/UNKNOWN 不自动恢复。仅独立批准恢复隔离/定时/外围后完成公网、Origin、业务实测。
6. **事故/恢复分离。** 任何 FAILED/BLOCKED/UNKNOWN 保留原始现场同代证据，先只读核 PID/双锁/清单/marker/工具/容器；F2 两标签不授予清理权，I3 只适用于已证明的准确事故状态，工具部分写入以后不得简单套用旧安全退出。不得重提、强杀、自动清 marker、重启 writer 或恢复整机覆盖数据。保护点 available 不是 restore；D4 全量故障/独立恢复实例、VM/DB 恢复实演仍 DEFERRED/NOT_RUN，restoreProven=false；完整 Lab 前置用户既往 WAIVED（非 PASS），G5_FORMAL_E2E_NOT_RUN，C1/自建CPython/R2保持暂停不取消。

**F7 交接：** 仅本地文档审阅，未晋级、发布、部署、快照、生产写入、重交或执行安装/G5；NO MIGRATION REQUIRED。新正式 S 与上述现场门禁仍未达。等待操作者明确审阅/授权 F7 远端，不能把本次审阅标为正式材料或生产准入 PASS。

### 0T.9 F7 正式现场阻断、安全退出及 F8 纳秒/微秒时间合同修复（2026-12-19 UTC）

#### F7 现场证据（操作者回执，不是本次 MCP 写入）

- F7 [PR #3129](https://github.com/sanqin888/sanqinMVP/pull/3129) 正式 S=`de79704de81935fbf5d8c9505214cd34258ac4b0`、[CI #7986](https://github.com/sanqin888/sanqinMVP/actions/runs/50434491158)、[publish #23](https://github.com/sanqin888/sanqinMVP/actions/runs/50438374047)。Mac CPython3.14.10 五 bootstrap、两 Runtime、PACK/VERIFY/PLAN 通过，sourceAuthenticated=true；真实材料比较仅 deploy_release.py/release_contract.py 两差异。新 Runtime SHA256 c6c435f530d02ff4dcc218b4956ae91bbb088c978f222ef8286347dd57b9dde9；旧 Runtime S=a84b72007e6b4e82c981101e56c897355757c0ff / SHA256 8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84；Kit 8f448c4c60cf1907d52b7543ba4552249e087fe9dba08f799518069355f253a8。VM Python3.10.12、五独立 bootstrap、Retain/readback PASS；RID `c66037b777a67e42dfafdd5b7733e64cf615d4091f0c2e19e1f832e8fb78799a`，历史28/28不变。
- 05:25:11–05:26:58Z 独立 Host Preflight 107s RC0；门店关闭并保护快照 Sanq-AWS-FI-de79704d-pre-20261219 available（05:41:24Z），非冻结后 Challenge/restore 证据。用户仅本轮豁免 Google Drive 独立读回 403，允许原 App 正常过期 Session 清理、不人工改 DB；保留业务隔离、冻结后快照、Offhost ACK、G5。Nginx 双 vhost 精确维护、Clover tunnel 暂停、三 timer 停止；12:56:45–12:57:01Z 独立批准的正常 backup 单次成功、三新本地 gzip PASS/上传日志。Origin/PUBLIC 32/32、日志16+16；fresh 独立预检113s RC0（API budget before 4999），但只读观察权限位全部 false；两条精确 sudoers 安装与 cold-cache 拒绝验证、Mac 15/15 client/offhost 私有目录和新 Attempt absent、原 manager absent。以上不能替代后台写入完全冻结或恢复实测。
- 13:15:32.615142Z–14:15:32.615142Z 仅本轮单次正式授权，Mac Attempt 已 durable/consumed，SHA256 89b3b8a3fb5386b1150f210f41cbf2acfafb2843d11bba440ee07d2b5dce07fe。13:15:43Z 唯一 submit 审计、13:15:55Z run 入口；InvocationID `f8b8d9632eb74a92bc989e43236e5a6a`、IID `001e4e523dccd9b40cd87782589e2d76f820c8393f5fd0947fcb1d12223ee4d7`。13:16:07Z initial 600000ms，13:17:52Z intent/marker（intent SHA256 c041d8226164b3dc0b9032a9021d3c174685fff56910de563f00686c425ccf4d）、13:18:07Z TEMPORARY_GATES、13:18:37Z **SAVED_WRITERS / ORIGINAL_RECORD / CONTRACT_REJECTED**；manual-cleanup 13:18:59Z **STOP_POST / INTENT_MARKER_ONLY / CONTRACT_REJECTED**。Manager failed/exit-code status 1、MainPID=ControlPID=0、evidence 返回未知/RC1。没有 writers.json、冻结、Recovery、Challenge、独立 CloudShell witness/Offhost ACK、工具写入、completion/G5；绝不标记 deadline failure 或成功，不重提。
- 同代 Docker 实际四行 StartedAt（VM 3.10.12 旧 parser 全部 REJECTED，非匿名合成数据）：api `2026-12-12T04:01:23.373764076Z`；ubereats-worker `2026-12-12T04:01:23.357695135Z`；web `2026-12-12T04:01:23.366254659Z`；db `2026-12-12T04:01:23.350883127Z`。四容器均 running/restart always/count0、原 App ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8。三临时 gates 精确且 loaded，Docker daemon/socket 仍 active、backup inactive，双锁 inode 285515/285516 idle、manager 无 jobs；旧 Runtime 18/18 通过，新 executor 10/10 absent。原 saved-writer 合同 regex 允许至9位，但 CPython3.10 fromisoformat 旧调用拒绝；新版解释器能够忽略微秒后的精度，不宜用于纳秒代际排序。独立预检此前仅观察 StartedAt 非空，未覆盖完整 saved row 合同。此为有现场直接复现支持的确定性缺陷，不宣称已排除所有其余下游阻断。
- 用户另批授权 **独立技术安全退出**：原双锁/同代/原字节准入 PASS，精确两 sudoers、三临时 gate、partial transaction originals 归档；旧 Runtime18/18、新10 absent、retention32/32、core containers4/4 unchanged、maintenance empty、installation-runs absent、failed unit 保留、外层隔离保持。证据 `/root/sanq-r6-f7-window-20261219/r6-f7-safe-exit`，Mac 已消费 Attempt 文件保留。该事故形态不能推广为后续阶段退出许可。
- 用户另批授权 **原有营业系统恢复**：原 Nginx 两文件/完整 effective SHA256 2fbddabdd452e3eb4f902eeefa20fbe5f1db0ec659d869dffc05a11041157d6c exact match、维护 worker drained、Clover 原隧道及三个原 timer 恢复、四 core container generation unchanged；证据 `/root/sanq-r6-f7-window-20261219/r6-f7-reopen`。本地三 readiness 200；Mac 公网五 URL（含 /en 和 API）200；直连源站默认公有 CA 校验 curl60 并非 HTTP 状态，之后读回两 vhost 同 Cloudflare Origin CA 指纹 05:F1:39:1D:07:CD:F0:15:A4:4E:46:B2:0F:02:37:A9:D9:D1:76:AB:22:F3:E0:26:92:E1:DE:0E:FE:CD:B1:F1，4 条健康/menu/API 200 与根路径308符合原配置。非公有 CA 不能作为直连公有信任证明；未收到人工 Admin/POS 业务及 timer catch-up 最终回执。原系统技术恢复，不等于 Runtime 首装成功、快照恢复证明或新 G5。

#### F8 代码边界及实测回归要求

- 从清洁隔离工作区最新 dev `af82229945f4e73b74ee0b93b77e041d081a54fe` 创建 `fix/runtime-r6-f8-nanosecond-timestamps`；已完整审阅 AGENTS/CI/publish/架构计划/工作日志/安装合同/本节/G5。代码 owner 保持 Runtime/Ops；本批仅本地审阅，未推送、未执行 lint/build/test、未操作生产。
- Docker lifetime：严格 UTC Z、有效 calendar、整秒或1–9位；仅将无分秒的 UTC 整秒交给 datetime，分秒右补至9位取整数作精确比较。相同瞬间不同拼写不能冒充新 generation，严格 greater-than；原 StartedAt、canonical JSON、SHA、id/Engine、restart/policy/DB 等原门禁不改写。抽取完整既有 saved writer rows 合同，`_docker_snapshot` 只读 baseline（独立及正式初段）与 `_installation_writers_value` 持久化复用，非法行在第一次写 intent/marker/gates 前必拒绝；持久与后续同代复核保持。
- 同类时间审查：release_contract 新纯微秒 parser，明确区分 Docker 0–9 与既有 RFC3339 0–6；普通 case 仅临时解析输入补至6，严格日历/显式偏移/未知 -00:00/offset range，原输入/摘要不变。VM job timestamp、release-state、intent、writers、snapshot、completion、deployment_plan 的 _utc（其 consumers 含 plan/store/job/maintenance/migrations）用此语义，原各自 UTC/offset、次序与新鲜度不变。Mac 独立 frames helper 供 snapshot evidence 与 offline preclear result；变量宽度原件先解析再排序，非字符串字典序，原件 digest 仍精确。固定6位 Z 的既有 frames/manual-witness 时间合同无同类缺口；Mac 固定3.14 的 AWS metadata 结构观察宽 ISO 解析保持，实际人工证据另经过严格 evidence timestamp；HTTP-date/monotonic deadline/本机生成的标准时间不混入纳秒合同。未修改 AWS/SSH/授权/TTL/协议、业务边界或 CI workflow。
- 已编写（未运行）四真实 StartedAt 观察/原件持久绑定、独立完整 Host Preflight（Compose null / Jammy sparse / system disk + 纳秒）、非法日期/10位在正常和只读路径提前拒绝且无记录/gate 操作、0–9 位与1ns代际正反例、同瞬间不同拼写、跨秒、新旧时间解析0–6位/时区/非法输入、部署计划/VM snapshot/Mac evidence 与变宽 offline completion digest/时序。需要最终精确 PR/development CI 实际运行 Release 默认与 CPython3.10、Mac3.14、Runtime/C1 适用 lanes；不得把编写/静态审阅当 PASS。保持 17 Runtime+Manifest、5 bootstrap、9 helper、3 drop-in、32 kit；release_contract 本已在两文件 ALLOWED_CHANGES，未新增 Runtime 允许差异。无迁移。
- 保持 F6 初段600、独立300、工具900/单项≤300/总7200、独立 StopPost/containment 及人工窗等合同；F7 少于600s阻断不是全路径容量证据。F8 本地通过审阅后另批授权 PR→实际 CI→dev；独立批准 main 并重新全量 CI、双 seal、原 archive、五源、Kit/RID、Retain、新 Host Preflight，保护快照、业务外围及后台隔离、备份和权限重新准入（旧 Google Drive 豁免不自动延续）、新 Attempt 单次提交、冻结后 Challenge 与独立 CloudShell witness、Offhost ACK、同代完成原件/27工具/三永久 gates、真实 G5、独立复业与恢复（仍 D4 deferred）。F7 RID/Attempt 不得重交、旧预保护快照不能代替新轮冻结后证据。FULL_LAB_INSTALL_PRECONDITION_WAIVED 非 PASS；F7_FAILED/F8_LOCAL_REVIEW / G5_FORMAL_E2E_NOT_RUN / PRODUCTION_NO-GO / restoreProven=false。

### 0T.10 F9 — 正式首装材料重新晋级前收口审查（2026-12-19 UTC；本地文档候选）

**结论：F8_MERGED_DEV_PR_CI_VERIFIED / F9_LOCAL_REVIEW / FIELD_ADMISSION_PENDING / PRODUCTION_NO-GO。** 本节以真实远端检查、源码、历史操作者原件回执与有限生产只读样本分别记账；不是新的生产安装许可。完整 Lab 前置豁免非 PASS，G5_FORMAL_E2E_NOT_RUN，D4 deferred，restoreProven=false；C1 自建解释器及 R2 不在本轮恢复范围。

#### A. 源码谱系和 Actions 证据

- 隔离工作区干净、无生产重叠；从最新 origin/dev `657dd3188a0ef29281f2fe42f071a0b5817ebb12` 建立 `docs/runtime-r6-f9-first-install-repromotion-audit`。当前 main `de79704de81935fbf5d8c9505214cd34258ac4b0`；共基 `af82229945f4e73b74ee0b93b77e041d081a54fe`；双向各 ahead=1 / behind=1，main 独有提交无文件增量，dev 独有 F8 21 文件（6 源、9 测试、6 文档）。未改变 App、DB schema/migration、依赖清单、CI/publish workflow 或成员清单。
- F1–F6 重新读实际 Actions：#3122/#7969、#3123/#7971、#3124/#7973、#3125/#7975、#3126/#7977、#3127/#7979 已成功；其中 F3 CI 10/10，F4 仅 scope 成功/9 按范围跳过，F1/F2/F5/F6 4 成功/6 按范围跳过。F3 独立 scoped lab [run 50346102376](https://github.com/sanqin888/sanqinMVP/actions/runs/50346102376) 实际 job 155311001858：Ubuntu systemd 249.11-0ubuntu3.23 / CPython 3.10.12，两个合成 service 的 historyResetObserved=2、serviceProjectionMatched=2；不是完整首装、真实容量或生产授权。
- F7 文档 #3128/#7981 scope-only；main 晋级 #3129/#7984、#7985 10/10，独立 main push [#7986 run 50434491158](https://github.com/sanqin888/sanqinMVP/actions/runs/50434491158) 10/10；[publish #23 run 50438374047](https://github.com/sanqin888/sanqinMVP/actions/runs/50438374047) 3/3。重新核两独立 commit status success：Runtime archive `c6c435f530d02ff4dcc218b4956ae91bbb088c978f222ef8286347dd57b9dde9`；paired image a=`627178946dc22544c29f12bc1361c220c844e8c8bd1c12f1d23eceea90a19497`、w=`9da81e6adc6ed4fb652954c33b13ea76075b084ba731b9cd5136e2273f5bb8d3`。这些是旧 F7 正式材料，不是新目标。
- F8 [PR #3130](https://github.com/sanqin888/sanqinMVP/pull/3130) 已 squash merge dev，最终 head `d49aff3d3df54c40892a36e70f2e515f78b0c3bf`，[CI #7987 run 50501532537](https://github.com/sanqin888/sanqinMVP/actions/runs/50501532537) SUCCESS（4 成功、6 合规跳过）；head 与 dev squash 的 21 文件 unified patch 一致。实际 ops job 155825827823：Mac CPython3.14.10 Linux fixtures 264 / 2.327s；Release 默认 Python 1938 / 619.878s（日志未给出默认解释器精确补丁版）；真实 CPython3.10.22 1938 / 846.400s；Runtime 1086 / 7.716s；C1 CPython3.12.15 412 / 2.675s，均 OK。独立 dev push [#7988 run 50505549575](https://github.com/sanqin888/sanqinMVP/actions/runs/50505549575) 初查 in_progress；远端交付前重读已 SUCCESS（scope、ops-checks、api-checks、build-test (api) 实际成功，6 按范围跳过）；不得把 PR CI 代替该运行，晋级前须核最新 dev。新晋级前须再次核最新 dev 精确 CI 与差异。
- 完整阅读 AGENTS、CI/change_scope/publish、scoped lab workflow；main push 须全必需 lane 实际成功，publish 仅同仓库 main push 成功 CI 的 exact workflow_run.head_sha；独立核两 seal、不可变镜像 digest、proof 与原归档，不以 tag、PR CI、历史 publish 或可变 latest 代替；F9 文档 CI 合规跳过不构成新 main 运行证据。

#### B. 固定交付和旧基线

- 旧 Runtime S=`a84b72007e6b4e82c981101e56c897355757c0ff`，旧 App A=`ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8`；两者分别为当前 F7 main 祖先（ahead 427/412、behind 0，merge-base 为各历史来源）；未来新 main 再查谱系。旧 Runtime [CI #7085](https://github.com/sanqin888/sanqinMVP/actions/runs/37801373887)、[publish #9](https://github.com/sanqin888/sanqinMVP/actions/runs/37801753900) 成功及独立 seals 重核；原 Runtime tar.gz SHA256=`8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84`。旧 Runtime artifact 11561507619、proof 11560264571 当前 expired=false、到期 2027-01-06T15:33:33Z；F7 archive/proof 17288804672/17289735571 到期 2027-03-19，均非新目标。立即优先保全旧 Runtime 原归档与 proof，但本审阅没有下载/转移/写入生产。GitHub transport ZIP 的摘要不是内部 tar.gz SHA256；重新取原封签归档过滤成员/规范 Manifest 与独立 seal。
- 对 17 个 Runtime 固定成员逐一取旧 S/当前 dev 的 Git blob（34 个独立检查，非 compare 文件截断推断），15 个完全相同；仅 `ops/release/deploy_release.py`（`5e15be3a2bc9aafc68acf50d5ee3128114449973` → `dfa37d9c24521b657a1491dc0ee00dbaf8ee3edc`）与 `ops/release/release_contract.py`（`3b5c2e35dd316207533c23e7604c09c069ccfa28` → `77180017ed575082be891ad69ba2957ad4d61675`）变化，既有 allowlist 不扩大。17+生成 Manifest，9 helper（deployment_plan、deployment_plan_store、collect_deployment_plan、release_job、maintenance_guard、migration_container、start_candidates、finalize_candidates、release_task），3 drop-in（docker.service、docker.socket、sanq-backup.service）；安装工具树 27=17+Manifest+9；Kit 32=原 archive 1+27 源（17+9+installer 1）+3 drop-in+delivery.json 1。Kit bootstrapCount=1 指 installer 条目，不免除独立五源。
- 当前 dev 的五独立 bootstrap 逐项 blob：install_minimal_executor.py `131c5702fe3ae47b475eb798c9e43b9ee51bdd12`、release_contract.py `77180017ed575082be891ad69ba2957ad4d61675`、build_bundle.py `939e858692d907934184ba3d657fb2498e14df26`、versioned_release_contract.py `2892ed71bb00821003778163cb6736d466008359`、runtime_trust.py `58d015f1f663f2039b8bb0d15cc4d96bf26360b6`。这些是 Git blob identity，不是新材料 SHA256；未来新 main 必须重新独立验五源原字节，VM 固定 /usr/bin/python3 -I -S -B。active bootstrap root 精确只允许新 S，另批锁内 handoff 时完整保全旧目录原件于 active root 外，不覆盖、不并列旧版本、不删除历史；本次不操作。固定 15 个 live Mac client 重新逐项与新 S 认证（F8 frames/evidence 已改；额外 sanq_install_result.py 为离线审核，不扩增 live 集合），固定实际 Mac Python 和私有 owner/mode。
- 旧 F7 Kit `8f448c4c60cf1907d52b7543ba4552249e087fe9dba08f799518069355f253a8`、RID `c66037b777a67e42dfafdd5b7733e64cf615d4091f0c2e19e1f832e8fb78799a`、IID `001e4e523dccd9b40cd87782589e2d76f820c8393f5fd0947fcb1d12223ee4d7`、Invocation `f8b8d9632eb74a92bc989e43236e5a6a`、durable Attempt SHA256 `89b3b8a3fb5386b1150f210f41cbf2acfafb2843d11bba440ee07d2b5dce07fe` 全部历史保留。不可重交/重置/覆盖、不得复用旧 seal/目标 Kit/RID/Challenge/ACK；只有已独立认证的旧 current Runtime 原件可作为新 Kit 的旧 baseline 输入。

#### C. 失败复盘、期限与当前现场局限

- F7 独立 Host Preflight 107/113s RC0，任务 13:16:07Z 初段开始，13:18:37Z saved writers 原件拒绝（150s），13:18:59Z StopPost INTENT_MARKER_ONLY 拒绝；四个真实 9 位 StartedAt 原值均被旧解析器拒绝。只持久化 intent/marker/三临时 gate，未获 writer 原件、未进入冻结/Challenge/ACK/工具写入。独立受权技术安全退出/复业：旧 Runtime 18/18、10新文件 absent、retention 32/32、四原容器、旧失败 unit 与 Mac attempt 保持。公网/Origin readiness 回执非 G5，Admin/POS、timer catch-up 未补证。旧预保护 snapshots available 非冻结后快照或恢复证明。
- F8 源码复核：Docker StartedAt 独立 0–9 位精确纳秒 UTC 合同，原始 byte/string、规范 JSON、摘要不改；同一 writer 行验证复用于只读 Docker snapshot 与保存原件，非法形状在 intent/marker/gate 前拒绝而不替代保存时复核；真实瞬间严格比较，等价精度零补同一瞬间不算新代；普通微秒 0–6 位及各自 zone/offset 合同独立、Mac 离线按瞬间比较。四生产真实值、无效日历/精度、1ns 顺序、正常保存/完整 preflight 负例及独立 Mac 回归进入真实 CI。未发现本审阅范围新的确定性源码阻断。intent-only cleanup 拒绝仍为有意 fail-closed：无完整 writer/handoff 不得伪装正常收尾；若未来已冻结或写入，必须独立审阅真实原件及 containment 资格，绝不可套用 F7 intent-only 技术退出。
- 保持 F6：只读 Host Preflight 独立300s、正常初段600s、工具写入阶段900s（每项含末项不超过300s）、其余正常阶段300s、manager 单项30s、任务绝对7200s；systemd start7200s/StopPost900s，客户端10000s、两 manual live exchange 各1800s且受总预算约束。人工申报窗口不超过1h 不是全链硬期限保证；正常阶段失败和 StopPost/containment 保持各自权限、预算，sync/fsync 可能晚返回则保留 UNKNOWN。92–94 context/920–940 manager 调用仅模型（工具段每 context 理论约9.6–9.8s 且未扣其他成本），F7 150s、113s 三次 baseline 不能外推 7+freeze、27 工具、G5 或真实容量。禁止用本地离线通过宣称现场时间已验证。
- 2026-12-19T15:37:19Z MCP 生产只读样本：4 个原 App 核心容器健康（A 如上、DB postgres:15-alpine），原 loopback 绑定；VM uptime约7d11h36m，内存1.9G/可用约1.0G、swap约650MiB、58G磁盘约34G可用/43%、load 0.51/0.28/0.25，Docker/MCP active，migration 汇总204 applied/1 rolled back/0 unresolved。此工具不提供本轮 root 私有 Runtime/manifest/锁/maintenance/manager 原件全量现场认证；当前样本、历史安全退出均不能填写新 Host Preflight Complete 或 readyToInstall。

#### D. 原 App 的后台写入独立准入（不得自动沿袭 F7 例外）

- 依据实际旧 App A 源码，而非未来 dev App：DataRetention 启动立即执行，同一事务内九项操作（过期 session/device、旧 auth challenge、invite、非成功旧 CheckoutIntent、messaging webhook payload trim/旧行删除、delivery event、messaging send）。Orders lifecycle outbox、scheduled order、delivery dispatch 启动/周期处理；Clover 每5秒 reconciliation；Uber worker enable 后 schedule(0)；Accounting canonical sale posting 与 automation scheduler。仅断 Nginx/Clover tunnel 或宣称门店停业，不证明业务后台无写入；原 App 重启后尤其要核准启动处理器，直到 G5、独立复业。
- 当前只读聚合样本：过期 session=1、device=0、旧 challenge=0、固定过期未认领/撤销 invite=0、旧非成功 checkout=0、旧 webhook=0（含 trim 子集）、旧 delivery=0、按默认 used-invite 90d 和 messaging-send 730d 的候选均0；这两个实际生产可配 TTL 未读取，默认值不是现场真实配置。Clover processing/creating_order 且 orderId 为空=0、Uber dispatch seed paid/making/ready 且 externalDeliveryId 为空=0；非全队列/在途/租约/未知支付/重试/到期任务证明。当前观察随时间变化，不是冻结证明。
- 新窗 START 前由受权操作者核实际 A 源、实际 TTL/enable 配置（只读非秘密必要字段）、所有清理 predicate、业务出站/入站 pending/in-flight、lease/retry、定时到期、provider callback 与重启/自然处理窗口；持续控制到 G5 完成。未能证明无未授权写入时，必须独立获得精确、有限的自然后台行为许可或另批实现有效控制，否则 STOP。F7 Session-only 与 Google Drive 独立读回豁免仅属旧轮，不可自动扩大到其他删除、出站、状态流转或新轮。禁止人工 DB 修改、直接改 .env/Compose 或借本审阅做业务重构。

#### E. 新一轮严格顺序（全部待独立实证）

1. F9 审阅后另授远端 PR/dev CI/合并；最新 dev 全所需真实运行成功（含 F8 独立 push），更新检查双向差异/谱系，无他项混入。另批晋级 main，获取**新 S** 独立 main 全 CI、publish 双 seal、原始 proof/archive；否则停。独立五 bootstrap/15 Mac 源，固定成员、旧 archive/Manifest 与仅两文件差异。以新 S 执行 inert pack/verify/plan 并重核 Kit SHA256；不允许把 sourceAuthenticated/ARTIFACTS_REVIEWED 当执行许可。
2. 独立授权 VM locked handoff/Retain，验证旧 bootstrap 与所有历史 retention/事故原件保存不变，私有材料读回新 Kit/current 原封签归档、新 RID；新 Host Preflight：目标/固定 SSH host key、准确 App/Runtime、两个锁与 manager/maintenance namespace、全部三次 baseline/Recovery Capture、真实 Python/API budget 前后≥3000、RC0 也只为 READONLY_HOST_PREFLIGHT_OBSERVED，权限/ready/restore 位仍 false。否则止。
3. 新维护窗另批授权：门店停业、正常备份≤26h 和可验证本地三件/独立远端读回（仅当本轮独立批准例外才可豁免相关附加读回），新预保护 Lightsail snapshot 同源且 available；各定时器/服务/锁/原配置/容器代际保全，Clover tunnel 停、精确 Nginx 入口控制，Origin 与 public 32/32（Origin 证书独立固定信任，public 正常 TLS），日志对应；并完成 D 的后台和真实隔离确认。最终新鲜 full Host Preflight 仍只读。两临时 exact-argv grants 仅新 S/RID manual-submit/evidence-query，独立审阅、visudo、cold-cache 负例和原 sudo policy；无广泛免密、无执行预试。private offhost 空、durable local Attempt 不存在、精确 target/identity 复核，另批单次 START 后不可重交。
4. 正式任务按新源冻结原 writer，DB 原代保持；持久原件和阶段 gate、恢复输入、同代证据满足后才发**冻结后 Challenge**。独立新命名同实例/区域/同盘 snapshot available，独立 sanq-operator CloudShell STS identity 与真实 AWS 原件、Mac 亲见后 durable fsync/index readback Offhost ACK，VM 重新验证才可进入工具写入（27成员/3永久 gate）。原 App 按原策略和精确代际合同恢复、StopPost/manager identity/result/privileged evidence 匹配，且业务外部及后台隔离继续。未到此不得宣称安装完整；任何 BLOCKED/UNKNOWN 禁止重复提交、保全原件，不猜测清 marker，独立判断 containment/技术退出条件。
5. 成功后只撤本轮 grants、保持外部业务隔离，独立 G5 授权真实 prepare --save（digest pull、隔离无网络只读 SQL inventory probe、持久私有 plan），真实 plan ID 固定身份/password sudo status/show-plan/logs/TTY。未 apply 的 RELEASE_INCOMPLETE / NO_RECORDED_MAINTENANCE 是合法观察；不造 plan、不 apply/rollback/migrate。再独立批准复业，验证恢复原 Nginx、Clover、timers、原/公网/本地 readiness 与真实业务、补 timer catch-up。D4 独立恢复实证继续 deferred；预保护和冻结后 snapshot available 不等于 restoreProven。

F9 仅六份中文文档；无源码变更，无本地 lint/build/test，未推远端、未晋级/发布/部署、未执行生产写入/快照/首装。等待用户本地审阅。

### 0T.11 F10 — F8/F9 真实冻结事故、旧 App 恢复、诊断修复候选（2026-12-20 UTC）

**F8_F9_FORMAL_INSTALL_FAILED / R1–R4_ORIGINAL_SERVICE_RESTORED / F10_A_MERGED_DEV_CI_VERIFIED / F10_B1_LOCAL_REVIEW / ROOT_CAUSE_UNRESOLVED / PRODUCTION_NO-GO。** 原任务失败、不得重交。F10-A 只修复确定的诊断缺陷；不能依据此修改直接宣告生产根因已修复。R6-E5 未完成、G5_FORMAL_E2E_NOT_RUN、D4 deferred、restoreProven=false。完整 Lab 既往豁免不等于通过。

#### A. 正式来源和新材料、现场准入

- F9 dev `c20b1213a1148d104d9c0e54258519fbb5122e10` / 独立 [CI #7990](https://github.com/sanqin888/sanqinMVP/actions/runs/50513457141) SUCCESS；main `8c60000e7b3d6ace31ad912217c751cd70f57de2` 相对 dev ahead3/behind0、文件差异0。独立 main push [CI #7994](https://github.com/sanqin888/sanqinMVP/actions/runs/50563825274) 10/10、[Publish #24](https://github.com/sanqin888/sanqinMVP/actions/runs/50567142257) 3/3、两独立 commit status seals success，F10 重新核实际远端。
- 操作者实际 Mac CPython3.14.10、20源逐项认证，Pack/Verify/Plan、仅两允许 Runtime 差异；新 Kit `8c6b0ab5a6901b665c651408943d2b3b715913a133ebb954e4fc644847e67652`，目标 Runtime tar `f404652fc31bc1be3efba2a1dfdc69eac1c355642caba189d8e500cbcd63e56f`，原 Runtime `a84b72007e6b4e82c981101e56c897355757c0ff` 原 archive SHA256 `8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84`。VM 双锁 handoff 旧五源保全、新五源、八历史组32件未变、新 RID `410f1b04faf65f37cf5014b0d3cfd3ad11a0aac7b9bb2a5fd6343b66938b3a1e` 四件独立读回，共9组36件；固定 target SHA256 `0a45ff8a702f57f607fa38915ad6dcdb0f9f28404dd4b2f72049c3bbb12d4537`。
- 独立 Host Preflight 116.09s RC0；真实旧 App `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8`，生产背景配置/候选独立审阅。新预保护 Lightsail snapshot Sanq-AWS-FI-8c60000e-pre-20261220 available（05:10:27Z，同实例、60GB），非冻结后 Challenge、未恢复验证。Nginx 入口/旧 worker drain、Clover 停、三 timer 暂停、Origin/public 32/32及日志对应、正式 backup batch 20261220_053406 三件本地及独立远端 hash 读回通过；最终独立 Host Preflight 107.01s RC0（仍全部权限/ready/restore 位 false）；两精确 grants 匹配，原隐藏 sudo 原件未加载未删，Mac 15源/agent/target/offhost/attempt absent 审核。此次现场准备完成后，操作者独立批准正式一次 START；不继承任何未来窗口授权。

#### B. 真实任务失败和证据边界

- IID `96b54e0815e91a23b0cf9a56c8b9493df920a4a9d2c703eee72e437dd7589abf`，invocation `dc4b4b27d6d34f00845a9f2a5ed2e701`，Mac durable Attempt 已消费，归档 digest `0b7d0f38b4839f9c71abd1ac803188df12fcbf4485116c90facb6315d5123acb`。06:38:40.675Z manager task entry；06:38:51.940Z 初段600s；06:40:23.673Z intent；06:40:52.265Z gate；06:41:23.548Z saved writers；06:41:38.528Z WRITER_FREEZE；06:42:21.480Z FREEZE_AND_VERIFY / CONTRACT_REJECTED；06:42:21.698Z 独立 cleanup 入口；06:42:44.750Z FAILURE_CONTAINMENT / CONTRACT_REJECTED，manager exit-code 1。主任务约221s；冻结阶段约43s；cleanup约23s（并非600/900预算耗尽的证据）。未发冻结后 Challenge、未作 Offhost ACK、没有 recovery pair 或工具写入；实际旧 Runtime 18/18、9 helper absent。
- 独立事故 archive SHA256 `522da57544c025e4ae372363a1053bfa25ab4cd33fc064b6f908de3da49bb00b`，本轮直接读取用户上传原件并对内部38项 SHA256 复核全部匹配；原件 root /root/sanq-f8f9-incident-96b54e08-htu6rfph，Mac 独立读回路径 SanQ-F8F9-Incident-96b54e08.nxmQjmTO。四原件 intent/writers/handoff/active 保全，失败同代 unit、retention、临时 gates、精确 sudoers、备份、Nginx、timer、Docker baseline、journal 不覆盖，不把私有内容复制进 Git。
- daemon 原件明确 API 收到 signal15 后30s仍未退出，06:42:21.182847265Z 强制退出；API exit137/OOMKilled=false，web/worker exit0，四角色原 ID/image/config/mount/restartCount/StartedAt 观察匹配、三个 writer 已停 restart=no、DB 原代 healthy。旧 App Dockerfile 直接 node main.js、API bootstrap 未显式启用 shutdown hooks，worker 则有；这是非优雅关停风险线索，不证明哪一个 Runtime assert 被拒。主任务进入冻结后若失败会先 containment 再泛化 FENCE_UNCONFIRMED，因此最后 stop 时间不可反推为正常冻结末项；StopPost 已观察后续 update 动作，但无精确 argv stdout/rc 或原始拒绝断言。原 journal 只有泛化 check，事件样本不完整；不得声称明确根因是 stop timeout、exit137、already-stopped 或任何其他未证实推断。既有 30s grace、45s stop CLI、初段600s/工具900s/任务7200s/StopPost900s 保持。

#### C. 独立事故恢复和业务验收

- R1 受权原地启动三原 writer（不是 recreate/pull/migrate），18 类后台候选聚合为0，DB 原代、四业务健康、局部/public readiness，维护 503 矩阵通过，三 restart policy 仍 no。R2 原件保全后精确撤2 grants/3 temporary drop-ins，原策略3/3，单 daemon-reload、active marker 按检查清除；失败 manager 与历史事务、所有 retained originals 保留。
- R3 原 Nginx symlink/effective SHA 恢复且旧 worker drained；第一次验收脚本以旧 /en/pos 404 阻断（真正 canonical /en/store/pos），后续仅继续未执行项，不重新 reload。Clover 原容器 start 后单个泛化 assertion 中断；独立只读核同一 ID/image/policy、运行、4个注册连接且错误0，未重启。R3 final 恢复三原 timer（APT Persistent catch-up 正常触发、backup 下一 08:30Z）、最终 HTTP 11/11，四原业务 container lifetimes 未再变，失败任务仍失败未重交。R1/R2/R3 独立回执：/root/sanq-f8f9-r1-r23gijg2、/root/sanq-f8f9-r2-uv79tncx、/root/sanq-f8f9-r3-final-ehlv5avx。
- R4 操作者明确实测确认：顾客主页和菜单正常加载；Admin 登录后后台、订单页正常加载；原 POS 设备登录后点餐页/订单列表正常加载。只记为旧业务实测范围内恢复，不冒充真实下单/支付/退款、timer 后续完成、全 DB restore 或 Runtime G5。

#### D. F10-A 诊断修复已交付、回归与后续门禁

- 干净 dev `c20b1213a1148d104d9c0e54258519fbb5122e10` 独立分支 `fix/runtime-r6-f10-writer-freeze-containment`；精确 installer blob `131c5702fe3ae47b475eb798c9e43b9ee51bdd12` 与归档源相同。完整 AGENTS、CI/scope、相关历史计划/合同/诊断及冻结测试审阅。本地既有 owner 实现固定 writer role/action 与 client admission/deadline/launch/read/timeout/limit/wait/exit/decode/output、身份/host/state/健康与 source/runtime/config/filesystem/backup/storage/gate/DB 观察 checkpoint。WRITER_FREEZE／WRITER_CONTAINMENT／STOP_POST 独立诊断 stage，COMMAND_ENTER/COMMAND_ACK 区分仅 CLI 回执（不授予冻结）；主任务 PRIMARY_REJECTED 在 containment 前保留，所有未知回执另记 COMMAND_UNKNOWN，最终 BLOCKED 恢复第一拒绝 checkpoint；独立 StopPost 每个未知动作可单独定位，最终状态确认后有未知依然拒绝。≤512B 非阻塞固定 journal、无 raw exception/stdout/stderr/argv/容器 ID/secret，失败不改变命令语义/边界。无重试新增、无 DB/业务/CI/workflow/依赖/权限/协议/schema/成员变更，F6 预算、双锁/严校验和失败保持冻结不放宽。
- 三测试文件七新增测试：固定 bounded journal 及失败、API 137 仍须完整观察/不可作成功授权、第一拒绝与后续 containment unknown 分离、零退出 exact stdout 与非零/错输出不同的 ACK、正常冻结身份漂移主因保留、StopPost 两 unknown 六动作不重复并拒绝、全部命令回执后的策略漂移仍精确拒绝。现有 CI 默认 Release、CPython3.10、Mac3.14.10、Runtime/C1 lanes 依 scope 执行。实际四个源码/测试 diff 在隔离 scratch 基于原 Git blob 以 git apply --check --whitespace=error-all 核验、静态应用后核新 blob，Python 3.10 语法解析全部通过，不执行代码或测试。MCP 无 lint/build/test 权限，未运行；当时等待远端授权。现已交付：F10-A [PR #3133](https://github.com/sanqin888/sanqinMVP/pull/3133) 最终 head `0b234bf63bb310ae6d177ff8bcfeed31f807a9a3`，[CI #7995](https://github.com/sanqin888/sanqinMVP/actions/runs/50600575327) SUCCESS，squash dev `4b5a37437e5fde240c2f023a816af9417f2a91f6`；独立 dev push [CI #7996](https://github.com/sanqin888/sanqinMVP/actions/runs/50606632403) SUCCESS（两次均 4 成功、6 按范围跳过）。无迁移。
- F10-B 建议（本地候选见 E）：只在可丢弃隔离 VM/runner 上复现实际 Docker/Jammy systemd 与四精确角色合成 fixture，保全每一固定检查结果，不使用生产凭据/数据。先定位可复现根因并作最小修复/回归。如不能复现，明确剩余未知并单独评估下一步，禁止仅凭 F10-A CI 或确知 exit137 直接重新晋级/START。原 App graceful shutdown 另事项需独立业务评估与授权。

#### E. F10-B1 — 独立隔离真实原语复现实验计划与本地候选

- F10-B1 从最新干净 dev `4b5a37437e5fde240c2f023a816af9417f2a91f6` 建立 `test/runtime-r6-f10b-writer-freeze-lab`，沿 F3 独立 PR lab 模式，仅三份实验/guard/workflow 文件与当前证据文档。实际所选 scratch 为 Debian 13、PID1 非 systemd，无 Docker/socket；MCP-workspace 无 lint/build/test 权限，不能执行真实隔离实验。三独立 GitHub-hosted Jammy runner（精确 systemd 249.11-0ubuntu3.23 / CPython3.10.12，实际 Docker client/server/API 版本记录；事故原件无可直接核对的 engine 版本，不宣称同版本）分别覆盖 graceful、API TERM 不退出经真实 30s stop 取得 137/non-OOM、真实 CLI 完成后实验边界注入 lost response。仅本地无网络静态合成 image（非 SanQ 应用、无 pull/push）和四精确角色/loopback 端口/合成 volume；DB 为健康合成进程，验证原代不被触碰，不冒充 PostgreSQL/业务验证。
- 实验复用现有 `_freeze_saved_installation_writers`、`_installation_writer_command`、`_bounded_host_client`（只将 subprocess cwd 映射到隔离根，旁路记录合成 CLI stdout/stderr/rc）、`_installation_writer_observation` 与 `_contain_failed_installation_task`。固定 synthetic loaded deny gate、真实 PID1 transient service/同 InvocationID 的独立 ExecStopPost、实际两 flock 和合成原件字节/identity 检查；以受限 adapter 替代生产全量 gate/owner/source/retention/originals 采集以及 native journal 发射，仅在实验中记录固定 checkpoint ENTER、事件、真实 CLI 及最终状态，不扩大任何 production allowlist。止于合成结果核验，非正式 Host Preflight/全三 gate/全原件/真实数据库/全首装/G5/restore 证明。无新生产代码、业务/公共合同、Runtime/Kit 交付成员、依赖清单、权限或标准 CI 变更。
- 实验判据：graceful 六动作真实 rc0/精确 stdout、冻结 observed、DB 原代与原件不变，独立真实 StopPost 在已退出 writer 上六动作各一次；forced 同一判据但 API 实际 grace 后 exit137/non-OOM，不能仅凭该状态宣告事故根因；lost-response 主阶段保留精确 PRIMARY_REJECTED、原集合 containment 安全拒绝，独立 StopPost 六动作各一次且保留 COMMAND_UNKNOWN、最终观察 stopped 仍非零拒绝。实验故意在已完成 run observation 后使 synthetic service 非零退出以触发真实独立 ExecStopPost，并且未预期主拒绝也保留 first rejection 供 StopPost。每个 case 每个 GitHub-hosted VM 独立，固定合成路径/身份、禁止已存在 SanQ 主机/项目/凭据、自托管 runner/替代 endpoint；禁止修改现有 `docker.service`、`docker.socket`、backup service、真实 App 或数据库，不自动复用、清理或启动历史事务。
- 本地候选仅 CPython3.10 grammar 与 YAML 静态语法核对；尚未执行任何 repo lint/build/test 或实验，CI/PR 均待审阅与明确远端授权。真实实验若不符环境、出现未预期拒绝或证据不完整须 fail closed，保留实际日志；若三个实验按预期通过，仅证明该合成边界，不证明事故根因。F10-B2 按 PR 实际 logs/精确 first rejection 与原保全证据复审，能定位再最小修复/回归，不能定位则明确剩余未知，另议扩大隔离实验。原 App graceful shutdown 另需业务评估和授权。仍 PRODUCTION_NO-GO；G5 未验、D4 deferred、restoreProven=false、完整 Lab 豁免非 PASS，原失败 Attempt/RID/IID/manager/retention 不重交、不覆盖。NO MIGRATION REQUIRED。

#### F. F10-B1 — 真实隔离复现结果 / F10-B2 本地修复候选

- F10-B1 [PR #3134](https://github.com/sanqin888/sanqinMVP/pull/3134)，精确 head `a7e4f6344d03be878aac64c70a02fe909ee61d6d`，base dev，OPEN 未合并。[标准 CI #7997](https://github.com/sanqin888/sanqinMVP/actions/runs/50651582930) SUCCESS，[独立 lab run 50651583057](https://github.com/sanqin888/sanqinMVP/actions/runs/50651583057) 三组 FAILURE： [graceful](https://github.com/sanqin888/sanqinMVP/actions/runs/50651583057/job/156294132155)、[forced](https://github.com/sanqin888/sanqinMVP/actions/runs/50651583057/job/156294132118)、[lost-response](https://github.com/sanqin888/sanqinMVP/actions/runs/50651583057/job/156294131859)。真实 Jammy systemd 249.11-0ubuntu3.23 / CPython3.10.12 / Docker client 与 server 28.0.4 API 1.48。
- 三组真实 `docker stop --time 30` 均 rc0、stderr 空、stdout 两行：`Flag --time has been deprecated, use --timeout instead` 后接完整合成容器 ID。现有 owner 仅接受完整 ID 或 ID+换行；graceful/forced 第一 web STOP_OUTPUT 即 PRIMARY_REJECTED/CONTRACT_REJECTED，containment 三个 STOP_OUTPUT 均 COMMAND_UNKNOWN，独立同代 StopPost 的已停止对象再次出现相同拒绝，最终 CONTAINMENT_UNKNOWN_COMMAND/BLOCKED。forced 的 API stop 在 containment 实耗约30.169s，但主拒绝打断该 case 后续完整观察，未取得预期的 exit137/non-OOM 证明。lost-response 保留原注入 API_DISABLE_RESTART_DECODE，额外三条真实 stop 未知；实演不符合原断言，保留失败，不削弱断言。该机制与历史 F8/F9 双拒绝高度吻合，但历史生产 CLI 版本及原 stdout 未保全，非唯一根因证明。
- F10-B2 本地已授权：改 `_saved_writer_args` 固定 argv 为 `docker stop -t 30 <完整原ID>`。[Docker 28 官方弃用说明](https://docs.docker.com/engine/deprecated/#--time-option-on-docker-stop-and-docker-restart) 说明长参数改名，[stop 文档](https://docs.docker.com/reference/cli/docker/container/stop/) 列出 `-t`；保持旧长参数时代已支持的短参数、无动态版本探测或执行回退，精确历史版本兼容性仍需现场另批只读核验。仅同一 Runtime/Ops bootstrap owner 的内部原子修复；共享 _bounded_host_client 仍只接受唯一固定 argv，30s daemon grace/45s client 与总期限、DB 排除、锁、原代观测、严格 stdout/rc、失败 UNKNOWN 及独立 StopPost 均不改变。新增/更新离线回归：三角色精确 argv、有合法 proof 仍拒绝非规范参数和改变 grace、真实弃用警告仍不产生 ACK。另属日常维护的 maintenance_guard 中两旧 flag 不在该首装缺陷路径，不修改。
- MCP-workspace 无 lint/build/test 执行权限，未执行测试；同一 PR 本地修复未提交/未推送。审阅后获远端授权方可追加同分支，须标准 CI（包括 Release 默认与 CPython3.10）和原三组真实 lab 全部成功：graceful 正常冻结、forced 真实 grace 后 exit137/non-OOM，lost-response 按设计拒绝、独立 StopPost 回执与状态校验；不得弱化断言或将 UNKNOWN 转成功。即使全部成功仅 scoped synthetic，不等于正式全链首装/G5/D4/restore。原失败 Attempt/RID/IID/manager/retention 保全且禁止重交；后续完整材料/source/认证/现场许可需独立授权。NO MIGRATION REQUIRED / PRODUCTION_NO-GO。

## 0S. 2026-12-17 UTC — R6-H6 现场证据 / R6-I 来源观察性能与预算

### 0S.1 已发生事实

- R6-H PR #3118 / CI #7957 SUCCESS，dev e95719d4，正式 main 3f75fabcc618825b6c3ed1f5de4866f25b5ac824 / CI #7962 / publish #21（49438416233）及双 seal 已核。Mac 5/5 Bootstrap、PACK/VERIFY/PLAN PASS，Kit 1c95fa5ebf1deb6139a64ef05d938a5b867f90ffe84ae30fc14b6a4c28770adf / RID 81e29e8fbb734fdfa70544abd45adf8045988e9f286f98dde4f4d4a68284798e，VM 七材料/旧 Bootstrap 保留、Retain/独立读回通过，六组24文件，原五组20文件 SHA256 不变；旧 Archive 与 Target 不变。R6-H6-3 CLOSED，未建立安装事务或消耗 Attempt。
- 17:03:59Z–17:09:49Z 正式独立 Host Preflight 返回 MIGRATIONS/BLOCKED、RC1。之后操作者保持原300s预算的只读诊断：第1、2完整 Snapshot 均通过（含 R6-H 历史迁移匹配、Effective Configuration、External Backup、Target Storage），269.87s 到 Recovery Capture，271.96s 到最终 Baseline Recheck，287.81s 第3轮 MIGRATIONS，首次 migration source GET 完成后第2次 inventory Docker 只读命令在 L1612 被拒：Host observation deadline exhausted。总346.85s，GitHub GET 1270（1158 Blob、9 Tree、103 other），网络334.47s（295.93 Blob、3.74 Tree、34.80 other），其余12.38s；初始 quota 4929/5000。不是新 checksum 阻断。maintenance 空、installation-runs absent、业务容器 healthy；没有持久 Recovery 归档、正式安装成功或 restore 证明。
- 已授权 R6-I；不重复执行旧失败预检。既有 `_observe_installed_runtime` 内3轮 Snapshot、每轮 migration 2次读取及204当前+6历史 Blob（4与当前重合），完整独立预检预计1260次 migration Blob 读取调用，最多206个不同对象；仅此项网络复用理论节约1054次 GET，现场0.255s/Blob 对应约269s，非新版本实测结果。正式初始 intent/gate/writer/freeze 前后还有多次完整复核，不能只优化独立 CLI。

### 0S.2 本地候选、同 owner 内部原子改动

- `release_contract.py` 内提供固定仓库/精确40小写十六进制 Git Blob path 的 invocation-local 内存复用：先实际 fetch，核 response SHA1、正整数长度、base64及 Git 对象原字节哈希；仅保存四字段原编码不可变序列化字节，hit 返回独立对象。上限2048对象/32MiB编码记录/单对象2MiB；饱和不缓存、走原认证，不缓存异常或无效响应。每个现有消费者仍按期望大小/Git SHA1/SHA256（适用时）及原 source/manifest/inventory 规则重新检查，不归一化历史或将缓存提升为授权。仅Blob新缓存，Commit/Tree/CI/Seal/lineage/contents等仍真实重读；既有单次 proof 内部局部去重及新鲜前后括号不变。无持久缓存、跨任务或新依赖。
- `install_minimal_executor._observe_installed_runtime` 持有同一次观察/完整首装调用的 Blob cache 和当前阶段 deadline 闭包；原各300s deadline 显式 reset 仍有效，快照交互 1800s 及安装 systemd Start 7200s/StopPost 900s 保持。每次 fetch 前后检查 deadline，实际 urllib socket timeout=min(15s,剩余)，阶段内 quota 原认证请求亦受约束；独立观察结束仍须未过期。网络 socket timeout 并非 DNS/慢速响应的强制整段硬截止，迟到结果不得成为成功、不得启动后续请求；不新增线程、进程、signal 或重试。初始 bootstrap/admission 在既有阶段外仍按原单请求15s，不扩大权限。
- 日常 `release_task.check_rollback/run_task` 复用 owner 的 bounded fetch 和独立 invocation cache；既有 rollback 300s、日常1800s 执行预算、systemd Start 2100s/StopPost 900s 不变。两个 locked freeze stage 的 quota 通过当前剩余时间约束原权威 require_vm_api_budget（不注入替代成功结果），context 在进入 arm 前结束。Standalone plan/rollback collector 主要检查 tree 与六历史原件、SQL review 逐项读取，未发现与首装相同的全清单重复 Blob 下载；不人为新增300s限制或重复 cache。正常任务下游经原 fetch port 共享 cache/预算；Recovery capture/scope 在线调用继承现有阶段 port，离线恢复原件验证仍用自身 fetch、原历史摘要、原 transcript 及原字段；不缓存动态状态或替换任何恢复证明。
- 事故 containment 和独立 StopPost 不使用正常观察的过期 fetch/预算/cache，不增加配额准入、时间或状态门槛；原有安全退出及异常保留不变。任务既有 local bounded runner 及 best-effort/独立 StopPost 分工不重设计。独立 root preflight 仅交互式 stderr 固定 checkpoint 及每50份/末尾迁移 Blob 验证计数，最多160条常规消息+终态，stdout 原 JSON/退出码不变；不输出路径/身份/原 SQL/PAT/错误原文。正式 task 继续原非阻塞 journal 与协议，cleanup 不新增进度 I/O。进度提示不是通过或权限。
- 新增 offline cache/transport/deadline/进度负例与完整独立 Host Preflight 204迁移/205历史/两精确兼容对象/六轮新鲜观察模拟 GET 0.26s 的容量级回归；原动态证据/数据库漂移拒绝测试保留。MCP-workspace 未运行测试/CI，模拟性能及生产尚未验证。保持17+Manifest、九helper、五bootstrap、32 Kit、三dropin、权限、CLI、schema/协议/迁移/恢复原件不变。新分支 fix/runtime-fi-r6i-source-observation-budget-20261217，等待本地审阅、PR/CI、用户晋级 main、双 seal、新材料及完整独立生产预检。R6-E未授权、G5未验、恢复D4 deferred、restoreProven=false / PRODUCTION-NO-GO。

## 0R. 2026-12-14 UTC — R6-G 现场验收 / R6-H 历史迁移兼容合同

### 0R.1 现场证据与根因

- R6-F PR #3116、CI #7951 SUCCESS、合并 dev b337fd09；正式 main S `13f699765db83942bc1d4cb89713e522b97023b6`，CI #7956 / publish #20（49357197100）与双 seal 已核验。Mac PACK/VERIFY/PLAN、VM 七材料与 Bootstrap 交接、正式 Retain 及独立读回通过。Kit SHA256 `613aece654af918f1adcf02b2672da40259b8e52e5f3b152d8c320e01d2a6408`；RID `ec85b53dc2a0e416e9cbe624793b810a592f3aa0ac4dec1175c3fcc6b14015bf`；五组 Retention/20 文件，旧 Archive、Target、历史原件保留。操作者 SSH 脚本初次 stdin 继承中断、无材料覆盖，改用 -n 和新交接目录后通过。
- R6-G4 首次观察已越过 SYSTEMD，FILESYSTEM 拒绝。操作者独立确认两资源目录为 ubuntu:ubuntu 0775，用户认可该循环 MP3 为遗留功能；仓库只有 Web RO mount，移除所属组写权限的现场回执为 0755/0755 PASS，未删除/移动资源、未改 Compose。随后完整预检越过 FILESYSTEM（含 Gzip）、PREREQUISITES、APPLICATION_BINDING，2026-12-14T20:23:43Z 返回 HOST_PREFLIGHT/MIGRATIONS BLOCKED、RC1、全部授权位 false；maintenance 空、installation-runs absent。此前各项仅首次观察通过，完整重复复核仍未验。声音退役是独立后续任务，不混入首装。
- 现役应用 `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8` 历史 Main CI #7127、publish #10、双 seal 和 main lineage 经独立查阅。现场精确 inventory/history 读取：204 SQL，205 历史行（204 applied / 1 rolled-back），无缺失/多余/重复 applied，恰有以下两笔 mismatch；未解决 failed 行无。旧历史 `20260905145500_add_order_user_stable_id` rolled-back checksum `3c9648da938290a7405fefa3a42616083d702dd93f620ac65c61bc3a0a6345bc` 保留，不改变状态。

| Migration | 原始 Git blob / SQL SHA256 / bytes | 现役 Git blob / SQL SHA256 / bytes | 后续修正迁移及精确身份 |
|---|---|---|---|
| 20260220230352_add_loyalty_account_update_at | fdce723a203c8569aa06d64210cb0b3196adfc46 / 7c26172a4ce38470f8495ac48609a71e76affebdc672998258c95ae4d4baa553 / 1311 | b15fdc6ca6ba2f831554c9038f4127d9816ab6e3 / 2be4cd11b8833ac023f949b3b2ea262cdc8498182ca51668df7c2c5af6922acd / 1314 | 20260303200631_add_payment_total_cents：977fe5635a370a0aee5794b9dfe0fecd309e3479 / ecd3b316d096458832e9d91f0335d251030b2cb57dd0bc2ed9a7c35447098ce5 / 243 |
| 20260403220018_add_uber_item_price_adjustment_percent | 183d432fe57e23fb810ce9b8171e95538ae7b0dd / 1c2c6fed81c684cad4a6fd5b226d062883442ae6dc78119d963fb4eadffd9b2e / 194 | 3269685ed1be943e5647116d6b8635c529a9fd63 / 606cb4497b95d91ae7bbacaf45e8118717ea3b2d77dd4a8b68df9d1dadff8ef5 / 193 | 20260403232838_revert_uber_item_price_adjustment_percent：1984f653786866b8702554c38f53c931466fe63f / b3e2541cdbba79efdfb25d93dd6867164b451573c242513cbdb50920a63ce9ff / 418 |

- 操作者按真实 Git blob bytes 核验，两笔 DB checksum=原始 SQL SHA256、Image checksum=修改版 SHA256、Image Git blob=修改版，两笔后续修正均 applied 且 checksum 匹配。第一笔原 commit 39ed7048、修改 ec89b95f，增加 AnalyticsEvent.id DEFAULT gen_random_uuid() 并改变排版，后续 20260303200631 DROP DEFAULT；第二笔 be4813af、删除 d5c86652、恢复 87a1abbc，仅末尾换行符变化，后续 20260403232838 移除两列。修正原件从现役准确 S 读取、Git SHA1/SHA256/长度固定。MCP 只读 pg_catalog 独立确认 AnalyticsEvent.id UUID NOT NULL 无 default，LoyaltyAccount.updatedAt timestamp(3) NOT NULL，UberItemChannelConfig.id 存在且两个旧价格列不存在；不据此宣称全量 schema replay/全库一致或恢复证明。
- 不改历史 SQL、数据库 history、schema、G5 或生产镜像。用户明确批准 R6-H 对精确历史身份兼容合同的修订与全调用链审计；生产写入及远端交付仍须独立批准。

### 0R.2 本地候选与边界

- `release_contract.py` 为单一 owner，固定两组方向性（旧 DB checksum → 已审阅修改版 inventory）及准确修正迁移。默认 SHA256 严格相等，只有完整 name/旧 checksum/新 blob SHA1、SHA256、长度及后续迁移同样精确 inventory+applied checksum 时才兼容；修正不得 pending/rolled-back/兼容替代。禁止按名称跳过、通用换行等价、第三版本或反向替代。独立 Git blob GET 对用到的三份原件分别核验编码、大小、Git SHA1、SHA256；无额外调用者输入、权威布尔或任意 fetch path。
- 首装 `_installation_migration_consistency` 保留严格结构、重复、unknown、failed、完整应用集合/无 pending，先收集唯一 applied map 再按共享规则比较；`_installation_migration_source` 仍核完整 tree 与所有 blob，并核实际使用的历史六份原件。正常 `deployment_plan._validate_body` 同规则、applied prefix 与 pending SQL 精确审批不变，离线读取/回滚 review 只作结构/身份判断，不赋予来源或执行权；`collect_deployment_plan.collect/collect_rollback` 仍核现有源树、镜像、lineage、历史读回并在返回前独立核使用的历史原件。正常与回滚的 precheck、arm 前 fresh collect、两锁与完整原计划对比沿现有路径；回滚 target inventory 必须为当前 inventory 原字节身份前缀、额外已应用 SQL 仍须独立兼容审阅。旧 controller 的 Prisma status/deploy、安全门禁不改，未执行真实 Prisma status/deploy。
- `migration_container.assert_applied_history` 仍比较全部旧行原值+精确批准增量；maintenance_guard、release_task、start/finalize 仍比较原计划、原历史及新鲜观察；Recovery host/capture/restore transcript 仍比较原始 history SHA256/行数，不需要也禁止将历史摘要归一化。原件字段、schemaVersion、plan ID 计算、审批、Mac/VM 协议、sudoers、CLI、预算、交付 17+Manifest/9 helper/5 bootstrap/32 kit 不变。release_contract 是已许可 Runtime 成员，其余三文件分别既有 bootstrap 与 helper，未新增 Runtime member；未新增业务上下文依赖。
- 两笔异常同时使用时每次实际来源核验最多增加 6 个固定只读 GitHub blob GET；首装 baseline 内重复观察仍独立获取、不跨观察缓存，无异常不增加历史 GET，不提高现有 API admission floor 或 timeout。完整首装实际 300s host 观察时间、真实 API quota/网络延迟待现场验收，不能根据静态计数保证。CI 新增历史原件离线 fixture 与首装/forward/rollback、未知差异、缺修正、pending/原始历史保留回归，尚未运行。基于固定 origin/dev 创建本地分支 fix/runtime-fi-r6h-historical-migration-20261214；远端未推送。待审阅、CI、用户晋级新 main、正式双 seal/五源/Kit/RID、完整独立 Host Preflight；此前全部原件保留、不重交历史 Attempt。R6-E 未授权，G5 未验，D4 恢复验证 deferred，restoreProven=false / PRODUCTION_NO-GO。

## 0Q. 2026-12-14 UTC — R6-D 现场证据 / R6-F Systemd 249 共享兼容修复

- 操作者现场 R6-D1/D2：正式 S a2257fe7b37af33dec2785d08fd814f50fdd5bff，Kit bcc312937752691914aa9bca5166cb787227b8d02e760f541e2b5a47a2611b15，旧 Archive 8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84，RID 2fc53226c84c33f28efc0cb5ab97311622de88a9aa30928ab6d26acdd52a93b7。五源、七材料、Retain/四持久原件及权限、原三组 Retention 12/12 摘要读回通过；R5 Bootstrap 完整归档保留。maintenance 空、installation-runs absent、原 sudoers 语法通过、四业务容器 healthy、Clover dev tunnel running。未提交安装 Attempt。
- D3：独立 AWS 目标与原 60 GiB 系统盘一致，原 target SHA256 0a45ff8a702f57f607fa38915ad6dcdb0f9f28404dd4b2f72049c3bbb12d4537，VM 私有交接校验通过。2026-12-14 06:36:52Z 开始独立 root preflight，返回 HOST_PREFLIGHT/SYSTEMD BLOCKED，所有授权位 false；前序 Runtime、配置、Docker 观察已到达下一检查，不宣称后续或最终复核成功。原件及 R6-D2 保持 CLOSED；不重交、不改 VM Bootstrap。
- 真实 Jammy 249.11-0ubuntu3.23：docker.service active/running，docker.socket active/running 且 Triggers=docker.service，backup service inactive/dead、timer active/waiting、上次退出 status=0；四 unit loaded、无 reload/drop-in，vendor 路径及 root 单链接 0644 backup unit、旧封存 service SHA256 相符。两 service 的 ExecStartPre/ExecStartPost/ExecStopPost 在 show 中缺失，加 --all 仍缺。R5-A #3109 的相同症状只覆盖安装任务自身（保留修复），Host Systemd/门禁/Recovery 路径仍是独立严格文本解析，Socket 仅接受 listening。拒绝原因属于源码平台兼容缺口；本批不通过改变生产 unit 或将缺失猜为空来修复。
- R6-F 在原安装器 owner 内收敛 Host 字段读取与 R5-A 的 typed-empty 证明规则。仅固定 docker.service、sanq-backup.service 的三个 Exec 空数组允许补证：精确 GetUnit/预构造 object path、固定 Service interface、签名 a(sasbttttuii) 及数组长度0、相同原始 show 读回；其他缺项/错对象/类型/非空/漂移/命令失败仍拒绝。完整 show 不加查询；复用原 root-only bounded client、固定环境/无 shell/同 deadline、原任务 InvocationID 与诊断检查。Socket 只接受 active/listening 或 active/running 且准确触发目标，仍完整核查磁盘、来源、权限、reload、DropInPaths 等。临时与永久门禁必须真实观察非空准确 deny/guard Hook，不接受空值代替。
- Recovery Capture 保留实际 show/GetUnit/get-property/原文读回的准确 argv 与原始 stdout，沿用现有 schemaVersion=1/commands 成员、原预算/哈希/权限。原固定 show argv 不变，旧完整记录仍可按原合同读取；新增命令仅限上述窄只读证据。离线 validator 按 manager 子序列严格重放并拒绝缺失、重复、乱序、未消费、错误类型或非空补证，scope 继续重放全部已存证据和比较 baseline，不访问当前 PID1；不重写历史包。此为既有证据采集行为内的扩展，不新增持久字段/文件或外部协议。
- 复审 maintenance_guard.py 的有效启动门禁查询（ExecStartPre 必须实际非空）、sanq_install.py 的 loaded status 两条非空命令与已定义 not-found 例外，二者无需新增空数组补证，不引入跨文件依赖/新交付件。继续静态复审 Filesystem/Prerequisites/Application Binding/Migrations/Effective Configuration/External Backup/Target Storage 的固定权限、格式/来源及资源门槛；未实际跑过后续检查，不预先放宽或宣称通过。
- 基线从 origin/dev 创建本地 fix/runtime-fi-r6f-systemd-platform-20261214。新增/更新离线回归：现场形态 running socket/sparse show、准确 typed proof 与拒绝分支、共享 gates/handover、完整独立预检模型、Recovery 原始证明保留及离线重放。操作者补充真实 Host D-Bus 只读回执：docker_2eservice 与 sanq_2dbackup_2eservice 对象均精确匹配，ExecStartPre/ExecStartPost/ExecStopPost 共 6/6 返回 a(sasbttttuii) 0，探针正常完成。fixture 仍是模型，真实返回形态已核验，不代表新安装器完整预检或正式门禁交接通过。MCP-workspace 无测试执行权限，本批测试/CI/架构 scanner 未执行；未提交/推送或生产写入。真实固定 Host D-Bus 查询已取证；远端 CI 及用户控制 main、正式新 S/Kit/RID、完整独立 D3 仍必需。R6-E 未授权、G5 未验、restoreProven=false、PRODUCTION_NO-GO。历史所有事故原件保留。

### R6-F 扩展审计：2026-12-07 至 14 的兼容修复及全部相关调用链

- b02e43c8 Lightsail 系统盘：Mac 与 VM 的 _system_disk_attachment_matches 现有独立实现逐行相同；Mac target/check-target、manual/原认证 peer、AWS metadata 两处及 EvidenceReview 共用 Mac 谓词；VM target、完整 D3、正式 target exchange、storage capture/replay、replacement target 均调用 VM 谓词。保留跨交付边界的双端验证，既有双端真实 shape/反例测试，不合并为新交付模块。
- 318367ff 历史 Release State：release.resolved_state_reason_matches 同时供安装配置（含 recovery scope）及 rollback plan 验证；release_task 状态时间解析使用 _release_state_utc。finalize_candidates 与 release_task 的严格新任务 completion reason 有意不接受历史例外，禁止将历史 reconciliation 误作本次成功；旧 controller 的基线 phase/SHA 检查不是完成权威。无需扩大旧例外。
- 685d97c0 / 8cf26bac Jammy：Mac status 仅允许明确 not-found/inactive/dead 的窄字段省略，loaded 两个命令必须非空；VM 历史查询与 active run/cleanup 的 typed proof 共享 R6-F 核心，Host/gates/handover/capture/replay 共用读字段路径。maintenance_guard 必须观察实际非空 guard，不补空值。
- 9fc1d0c8 GitHub API：release_contract.github_json 为安装、日常发布/回滚、runtime 来源验证的共享读取 owner；正式 retain/submit/intent、独立预检首尾与日常 arm 路径使用固定额度检查。CI/Mac、本地状态、事故 containment 与 MCP 账户保持各自边界；不把网络额度作为本地安全退出条件，不添加匿名回退或重试。新 Runtime 安装后才由其已交付版本实施日常路径；未实测配额总消耗。
- 55a5998c Darwin TTY：唯一由 Python 直接轮询的 /dev/tty 在 sanq_install_manual_live_peer 使用 SelectSelector；sanq_deploy_manual 将 stdin 交 SSH，仅轮询子进程 pipe；sanq_deploy、sanq_install_live 亦只轮询 pipe，VM Linux 观察及帧 IO 不属于 Darwin /dev/tty 风险。保留原进程、期限和权限行为。
- 1ecb4dbc Compose null：_docker_snapshot 同时供 preflight（含正式首装及重验）、recovery capture、离线 scope；migration_container 的明确 Entrypoint/Cmd 是独立固定执行合同，不适用继承。加强既有 R6-F 独立预检模型，使七个 null 字段、worker 显式命令、Jammy sparse/running 与 AWS 缺 isAttached 的原始 target 同时出现；核 recoveryInputsObserved、目标摘要、双额度门槛、容器与 target 原件不变、无事务/marker。此前各单项测试保留。
- 8f32b948 R6-B 早期 cleanup：成功 StopPost 与失败 containment（manual/原认证）共用 _installation_cleanup_originals；明确不存在 namespace 且 maintenance 空仅诊断 ORIGINALS_ABSENT、仍拒绝。未知/部分原件保持阻断，不能作为成功或重提许可。R5-B 的固定诊断不改变此判断。
- 以上为已定位源码调用/相关关键词的静态审计，未发现上述既有修复另一个需要同类生产源码改动的路径。远端 dev@391a1f79 与本地 HEAD 8f32b948 经 GitHub compare 显示远端领先三个提交但文件差异为空；保持现有未提交 R6-F 分支，不丢弃工作，推送前再核基线。无新架构、依赖、协议或安全边界变更。组合回归未运行，实际完整 D3、G5、restore 仍未验证。

### R6-F CI #7949 失败与本地测试修正

- PR #3116，head 78ccd4bfd079a51d1da29729ed9b333d89f73d1a；CI #7949（49231867041）失败。Mac CPython 3.14 lane 262/262 PASS；Release 1875 tests / 1 ERROR（1047.314s），失败为 test_installation_recovery_scope.test_missing_repeat_and_extra_duplicate_observations_are_rejected。API aggregate/build 因 ops-checks 前置失败而拒绝；CPython 3.10 lane 未执行。
- R6-F 的严格 manager transcript 重放在 _installation_recovery_entries 构造归档时已拒绝重复 Systemd 记录（unused recovery manager observation），旧负例先调用合法生产 builder 构造非法归档，异常发生在旧 assertRaises 外。保留原缺失重复 Docker 观察的离线拒绝；明确重复 backup timer 记录，分别断言生产 builder 提前拒绝、独立构造自洽哈希和规范 USTAR/index/receipt 的恶意测试归档仍被真实离线 scope 拒绝。不 mock 验证器、不修改生产源码或弱化既有验证。测试修正本地待审，未执行新 CI，PR 尚未合并、生产 NO-GO。

### R6-F CI #7950 外层拒绝消息断言修正

- PR #3116，head 9ea8ac9882787abb32a8de81502efcf3d59728a4；CI #7950（49234962753）失败。Mac 262/262 PASS；Release 1875 tests / 1 FAIL（918.488s），仍为 test_missing_repeat_and_extra_duplicate_observations_are_rejected，但已执行到离线 scope 最终断言：实际 invalid recovery package scope 与错误预期 unused recovery manager observation 不匹配。归档生成端的特定拒绝及独立规范归档/receipt 构造与外层摘要校验已通过。CPython 3.10 尚未运行，API aggregate/build 因前置失败阻断。
- 复核 release_contract.ReleaseContractError(ValueError)、_installation_recovery_scope 的既有 ValueError catch 及 from None 固定对外错误。仅修正 consumer 断言为精确 ^invalid recovery package scope$，保留 builder 特定错误断言、缺失 Docker 观察负例及外部构造原件校验，不改生产源码、错误转换、安全门禁或 CI。MCP 无执行权限，修正本地待审，未推送、未合并、生产 NO-GO。

## 0P. 2026-12-14 UTC — R6-A 合并 / R6-B/C 只读预检候选

- R6-A [PR #3113](https://github.com/sanqin888/sanqinMVP/pull/3113)，head 6b0aa7b9ca20cd998eb083becacbc21647852b39，[CI #7941](https://github.com/sanqin888/sanqinMVP/actions/runs/49206534355) SUCCESS（4成功、6按范围跳过），dev 合并 1ecb4dbc6014766a84f14758245b834b1b3c4d04。仅源码/离线 CI，不宣称生产 Docker 后续检查通过。
- 用户批准在既有权限和安全边界内前置完整独立只读 Host Preflight。R6-B 保留同代 manager 与两锁/retained/bootstrap/事务核验；仅在固定 installation-runs 路径 lstat 等效检查明确 ENOENT 且 maintenance 为空时，以 STOP_POST/ORIGINALS_ABSENT CONTRACT_REJECTED 分类，非零退出。未知 marker/权限/部分事务/已有原件不视为安全退出；不写证据、不恢复/停止 writer、不跳过已有 containment，也不把 absence 当作历史无写入证明。
- R6-C 在同一 VM owner 新增直接 root CLI `installation-host-preflight --source-sha S --retention-id RID`；仅精确 argv，既有 /usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/S/ops/release/install_minimal_executor.py，stdin 从用户独立核验的有限 canonical target JSON 文件重定向（最多65536字节，不能接受任意路径参数、无 SSH 扩展或 sudoers 新 grant）。沿用五源 FD/正式 main seal/retention/两锁/300s host observation deadline/实际 API budget 门禁。复用全套 Runtime、configuration、Docker、Systemd、filesystem、prerequisites、application binding、migration parity、effective configuration、external backup、target/storage 与正式 intent 前内存 recovery capture（含原始 host/storage capture、所有 retained history、namespace），加最终基线、原件、来源与 namespace 复核。无 intent/marker/临时门禁/冻结/持久 recovery/快照/写工具/清理/attempt/manager 启动。既有正式观察链仍实时复核，不读取预检结果。
- 输出仅固定摘要及 source/retention/target digest/application SHA，成功 READONLY_HOST_PREFLIGHT_OBSERVED/RC0，失败 BLOCKED/RC1（规范身份的观察异常附固定 stage/check，不回显原文/traceback；错误 argv 保持拒绝）；preflight scope 仅内存诊断，不写 Journal。全部安装授权、恢复、hostPreflightComplete 等权威标志保持 false，requiresHostRecheck=true。此结果不证明 active installation manager、本轮业务冻结、snapshot、Offhost ACK、安装或恢复；无签发 permit。新增隔离 fixture 回归（完整 capture、双锁、无写入/submit、错误 target/source/Docker、早期 cleanup、CLI 精确参数/拒绝）；MCP-workspace 无执行权限，未运行 R6-B/C CI。
- R6-D：用户审阅、PR CI、合并 dev 后由用户晋级 main；新 SHA 需 main CI、双 image seal、Runtime Archive、独立五源、Kit/RID；保留旧材料，单独授权 provision/retain 后用 root 在营业未隔离前执行上述只读入口。先检查配额、备份、资源，避免与更新/备份并发。若任一检查失败，保持 NO-GO，不消耗 Mac Attempt，不为绕过预检放宽门禁。通过后仍须新的独立窗口、保护快照、业务控制、临时精确 grants、单次 Submit/Root 创建例外及 G5/营业恢复审批。正式快照与恢复未证实。完整 Lab WAIVED 非 PASS；D4 deferred，restoreProven=false。

## 0O. 2026-12-14 UTC — R5 生产事故收口与 R6-A Compose 命令继承修复

- 正式 main S `5e3a52f7542b23a8de87a17f93649947bff0780b`，RID `04c2e9c21dcfa2d2feac34ec3fc8a3d20baaec2c7d3ad1efc157d72954437c2f`。用户批准本轮单次提交及限定 Root 快照创建例外；该授权已用尽提交，不继承新轮。2026-12-14 03:15:58.489951Z Mac Attempt 持久化，03:16:12Z systemd run、03:16:23Z Target Exchange、03:16:49Z HOST_PREFLIGHT/DOCKER CONTRACT_REJECTED；同 invocation `d4718ff96e514111bdab89bafc0acf43`，03:17:11Z StopPost ORIGINALS IO_ERROR，submit 失败。R5-A 初次 manager context 与 R5-B 现场诊断有效；没有 Challenge/Offhost ACK/安装事务/Writer Freeze/工具写入/G5。
- 独立 Root 只读复现 `_docker_snapshot` L1711（旧 S），静态拒绝原因 container command differs from reviewed Compose/image。Docker 29.2.1 / Compose 5.0.2；web/api/db 的 Cmd/Entrypoint、worker Entrypoint 共7项展开 JSON null，而实际与镜像默认值一致；worker 显式 Cmd 正常。旧 1/8、按继承语义 8/8。确认的是这八字段的根因，不代表后续 Docker/全部 Host Preflight 已通过。Cleanup 的缺少 installation-runs 与读取既有原件控制流一致，确切 IO_ERROR 子原因未独立验证；不把失败 StopPost 当作成功 containment。
- R5-E2 经用户授权安全退出：failed unit 同 invocation/两 PID 0，双锁 idle，原 Runtime 18/18 字节相同、10新文件 absent、四原容器 ID/StartedAt/always 均不变。两临时 grants 撤销，冷缓存 evidence 返回 password required，backup grant 保留；原 Nginx 摘要 2fbddabdd452e3eb4f902eeefa20fbe5f1db0ec659d869dffc05a11041157d6c、维护 worker 排空；原 Clover tunnel 与 APT timers 恢复、backup timer active。Root 本地/Origin 3健康路径200、首页308；Mac 公网三路径及跟随重定向首页200；Mac Attempt 摘要 2f150a2d632b435663a6f30ad4eff748ad67a66753b3ddb9963849d08030fd59 未变。原件留 /root/sanq-r5-window-20261213/safe-exit-evidence；预维护快照 Sanq-AWS-FI-5e3a52f7-pre-20261213 available（非冻结后快照、非恢复证明）。技术安全退出 PASS；Admin/POS/会员/Clover实际业务人工验收待回执。未重置 failed unit、未重交、未恢复整机。
- R6-A 本地候选：既有 Docker owner 按显式 null/缺键继承镜像默认值，非空 argv/空列表均保持严格覆盖，拒绝非法类型和实际值不一致；非 null entrypoint 且 command 缺省/null 的组合尚未取证，保守拒绝而非错误继承 CMD（Docker 官方 container-spec）。不改发布来源/镜像 digest/容器/挂载/权限/事务/协议/依赖/交付集合。增加四容器回归、漂移负例、显式空命令/入口覆盖和非法类型负例。后续 PR #3113 / CI #7941 SUCCESS，dev@1ecb4dbc（见0P）。
- 历史下一步 R6-B 审阅早期失败分类；R6-C/D 提议将现有完整只读 Host Preflight 前置为下一轮必验，新增入口/权限或失败处置合同须先明确授权。原正式安装必须 fresh recheck；不得为赶午夜跳过 CI、用户 main 晋级、新 S/Kit/RID、独立只读预检、保护快照、业务隔离及新授权。G5 未运行、D4 完整故障/恢复 deferred、restoreProven=false、PRODUCTION_NO-GO。

## 0N. 2026-12-12 UTC — R5-C1 验收与 R5-D 生产首用决议

**R5_A_B_MERGED / R5_C1_SCOPED_PASS_CLOSED / FULL_LAB_INSTALL_PRECONDITION_WAIVED / G5_DEFERRED_TO_SAME_PRODUCTION_WINDOW_NOT_RUN / R5_D1_LOCAL_REVIEW / PRODUCTION_NO-GO。** 本节为当前执行顺序，优先于 0M/0L 的历史前置门禁及旧 G5 状态。2026-12-12 用户明确授权“取消完整 Lab 首装前置要求，将完整首装及 G5 验收改为生产维护窗口内验证，并接受相应的停业及恢复风险。” 不再建设完整 G3 Lab 业务环境作为本轮前置；未执行的全链路测试不记 PASS。此为验证地点/时序的受控调整，不授权生产写入、提交、AWS 快照、恢复、应用发布或 Git 远端交付。

### R5-C1 现场证据（操作者回执，非 MCP 直连 Lab）

- PR #3109 / CI #7931 (48933696715) SUCCESS，dev 8cf26bac；PR #3110 / CI #7933 (48938952010) SUCCESS，合并 dev a010adb3d6cad197fc8fd9f843e74e90ce5192a9。实验使用此 dev 精确五 bootstrap 源，非正式 main seal/Kit；Archive 120920 bytes SHA256 71d3adc23e252ed93e1ae4bc1a3b7af6582ead82f435d607887d02546ab6dd44，8/8 分块、5/5 Git blob、落盘五源码摘要匹配。执行器 SHA256 d9178e10eb37d8a393cb5eee9926ab87398b46a4b956c3a971c5275cfdca973a，Git blob 456f2b8bdc3deaba0c6c037d0430827a06af1d63。
- 独立 AWS G3 Lab（SanQ-G3-LAB-20261205，实例 ARN 前缀 5775cb43，Instance ID i-002a5674e6ab441d3），Ubuntu 22.04.5 / systemd 249.11-0ubuntu3.23 / CPython 3.10.12 / cgroup v2，与 R4 故障 Systemd/Python 同版本；kernel 6.8.0-1069-aws。无 Docker/业务数据/Runtime/PAT。三份 BASE/SUDO-READY/TIMING 历史 Lab 快照单项查询均 available、60 GiB、同 Lab ARN；GetInstanceSnapshots 拒绝，未扩 IAM。未创建新快照；available 非恢复证明。
- 在原本不存在的 /opt/sanq 下建立 root 私有五 bootstrap、空 runtime、空 installations/maintenance、双锁；未构造虚假 retained record 或 plan。直接以原 _installation_task_submit_args 等效 argv 启动一次真实 transient unit（不调用公开 submit，不消耗 Mac Attempt，不认证正式材料）；实验 RID 73284476a21fac2f22c78b9ea03ea27006b1133ffd9bdd376405fab7753ee5d4，invocation bdaa7cabcece40fa956fc7a8aa97956d。2026-12-12 16:52:33.763333Z 开始，16:52:34.393842Z 最终 failed/exit-code；Main PID 41624、StopPost PID 41633，均 RC1，stdout/stderr 均 0 bytes。
- 两个真实角色的 Journal 各有 TASK_ENTRY BOOTSTRAP ENTER、MANAGER_CONTEXT BOOTSTRAP ENTER、TASK_ENTRY RETAINED_MATERIALS BLOCKED IO_ERROR；_UID=0、准确 unit、同 invocation、不同 PID。按未改源码的控制流，两者均通过完整初次 manager context 与返回身份断言，随后在空材料路径阻断。初次终端/取证仅见4条，补充只读获得全部6条，不重跑；最终 diagnostics-final.jsonl SHA256 4dff9eb0a7f4636ec71f17994df4264fe8d8a6b32b51aed521b25b50c198b159（原件保留 Lab /root/sanq-r5-c1-incoming/live-task-evidence/，非 Git 附件）。Manager Context ENTER 至材料 BLOCKED 分别 52.311ms/55.759ms，非单独 busctl 或 Journal 成本。
- 退出后同 unit 独立只读：41 属性中 36 项有文本输出（包含显式空值），缺 EnvironmentFiles、ExecCondition、ExecStartPre、ExecStartPost、ExecStop；GetUnit 精确路径、a(sb) 0 与四项 a(sasbttttuii) 0，invocation 不变。结合真实角色通过证明本平台兼容修复有效；不宣称每次活态 D-Bus 原件均被独立捕获，不追溯断言 R4 的首个实际失败检查点。
- 最终双锁 inode 289785/289786 原样、root0600 单链接；runtime/installations/maintenance 空、installation-runs 与认证路径 absent；MainPID=ControlPID=0、Result=exit-code、ActiveState=failed、invocation 一致。操作者最终 R5-C1 FINAL ACCEPTANCE PASS。保留实验 unit、目录、证据及三快照，不 reset-failed、不重交、不删除。R5-C1 仅证明真实 run/cleanup 初始 Context、预期拒绝和正常 Journal 接收；未验 submit、材料后 generation recheck、实际 writer freeze、完整成功/失败 containment、clean StopPost、三帧/真实 snapshot/offhost、Journal 故障/限额实测、G5 或恢复。

### R5-D1 — 发布前只读审计与范围

- MCP 2026-12-12 17:23:18Z 生产四容器健康、Docker/MCP tunnel active、available memory 1.0 GiB、root free 34 GiB、现役 Application ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8。容量为采样，窗口重验 ≥512 MiB、≥5 GiB；现役 Runtime a84b72007e6b4e82c981101e56c897355757c0ff 为 R4 安全退出历史证据，未在本批独立读取现场所有字节。新窗口重新核 18/18、原状态/锁/retention/marker、四容器身份/挂载/有效配置/迁移历史、备份时效（≤26h）、Systemd/外部备份脚本、源/盘/SSH/权限、PAT 及 quota。不能以健康替代安装预检。
- GitHub 当前 main=60686798a5d4ecc2ae42e46841e393d09be197c5，dev=a010adb3...；比较显示 diverged（dev ahead2/behind1），共同祖先 edc2b5abb3e87957933449d3462ab9c17653bb7e；共同祖先→main 比较无文件变化。共同祖先→dev 仅 Runtime 安装器、五测试文件及四文档，未见业务源码/schema/migration 改动。本批亦仅文档。晋级时重新核完整差异/lineage，不 force-push，不自行创建 main PR；用户控制正式晋级。发布不等于部署应用。
- 未核现场新鲜业务写入控制、备份可用性/恢复实物、独立救援、精确授权、PAT quota 或新 S/Kit/RID；上述为下一步门禁非 PASS。特别注意既有 installer 成功路径会启动原应用、恢复 restart policy、清 marker，G5 不得依赖已清 marker 或仅关门 UI；须独立阻断 Web/POS/第三方/provider callback、worker/定时写入等实际业务副作用，允许必要健康读和审定 G5 验证。若现有控制无法验证，NO-GO，不擅自改变 owner/权限/协议或假定 Nginx 单独足够。

### R5-D2–D6 执行门禁（顺序，均未执行）

1. D2：本地文档审阅→用户授权 PR/dev CI→用户晋级 main。精确新 S 的 main push CI SUCCESS、publish-images SUCCESS、API/Web 配对 digest seal、Runtime Archive 与 proof 全核；对新 S 的五 bootstrap 逐字节核 C1 实验来源及其他代码变化，变化需重新审阅/决定补测。不能用 dev SHA 或 R4 seal 替代。目标只是 Runtime 首装，不切换 Application 镜像，不执行迁移。
2. D3：在 Mac 固定解释器与原固定生产 SSH profile 下准备新 S 的正式 Kit、历史 Runtime 原件（旧 archive SHA256 8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84）及独立五源；pack/verify/plan、真实身份/原件/额度与权限复核。新 RID/Attempt/offhost，禁止复用 R3/R4 或 Lab 身份/原件作为本轮准入；不覆盖历史证据。涉及 VM 落盘的 bootstrap/retain 待 D4 保护点及明确授权后执行。
3. D4：单独确认非营业维护窗口、独立 root 救援通道及事故恢复计划，先核新鲜本地/外部备份及单盘覆盖，另行批准并创建新生产预维护整机保护快照，独立核 available/来源/时间；快照含 root PAT 等私有配置，受限保存，恢复后复核/换证。预维护快照不是冻结后 challenge 快照，不证明恢复。核原 sudo 密码策略/backup grant、无未知任务/事务/marker/双锁冲突；经分别批准安装新 bootstrap/retain、精确新 RID submit/evidence grants、外部入口隔离与第三方停接/排空、定时冲突控制。复验内网健康、Origin/public 允许与拒绝矩阵及日志关联、POS/Admin/供应商控制及其在原应用重启后的持续有效性。无独立业务控制或无法准备真实 G5 plan 则不提交。
4. D5：仅在上述门禁全部实际满足、另获一次明确 submit 与本轮 AWS 创建身份/窗口授权后，真实 Mac START、create-only Attempt、固定 SSH/TTY、正式 manual-submit。原任务冻结原 writer/保留恢复原件后，按本轮新 challenge 创建一份新手动快照，独立 sanq-operator 只读见证/原件离机 fsync/index ACK；保留 1800s 原共享预算（不是1小时人工声明窗口），不得复用预保护快照或旧 Root 例外、不得自动重交。完成后核真实 manager/同代原件/工具来源/原应用与 DB/策略/marker，不以 stdout/SSH RC0、journal 或预清 marker audit 单独证明成功。
5. D6：维持独立营业控制，使用已安装正式工具真实 prepare --save（准确目标/权限/持久计划写入另批授权，不为验证执行 apply/rollback），真实 plan ID 的 Mac 正式交互 sudo status/show-plan/logs、结果及 TTY 恢复、原件关联；核原应用版本与 DB/容器健康、工具 Manifest/文件、权限/锁/临时 grant 撤销、备份及外围控制。在独立批准恢复营业时恢复受审 Nginx/第三方/定时策略并核公开/Origin/API/菜单/Admin/POS 等业务验证矩阵；不提前开放交易或正式发布。G5 未通过/UNKNOWN 时不自动放行业务；如安装失败或未知，依据实际阶段和原件保持控制、取证，单独审议安全退出/恢复，不擅自清 marker、reset-failed、重启原 writer 或恢复快照覆盖新数据。维护窗口结束不是放行理由。

### 不变边界

完整 Lab 首装前置 WAIVED（未运行），G5 后置但仍必验，D4 全量隔离故障/完整 VM/DB 恢复实演 DEFERRED/NOT_RUN；restoreProven=false、不得标无保留 MINIMAL_EXECUTOR_COMPLETE。C1 受保护加载、自建 CPython3.12.15、R2 暂停不取消。原来源/固定交付集合/双锁/权限/1800s/人工独立见证/失败冻结/CI 合同不改；R4 事故及两保护快照、新旧 retention/Attempt 均保留，不重交。此次仅在隔离 workspace 编辑中文文档，未运行新 CI、未提交/推送、未操作 AWS 或生产。

## 0M. 2026-12-12 UTC — R5-B safe stage diagnostics

- R5-A PR #3109，CI #7931（48933696715）SUCCESS，squash 合并 dev@8cf26bac282814c587df58a22164d62db9c93979；仅离线 CI，不是实际 systemd 249 活任务证明。
- dev@8cf26bac，本地分支 `fix/runtime-fi-r5b-safe-stage-diagnostics-20261212`。内部原子修复，仅诊断，不新增 CLI、sudoers、Manager property、持久文件/事务字段或 Mac 协议。既有 root-only bootstrap、五源码绑定、原双锁、期限、写权限、失败 containment 及所有状态权威保持。
- R5-B 在既有 install_minimal_executor.py owner 内加入 role-local ContextVar 诊断检查点，固定阶段/check/event/reason 和规范 S/RID；仅固定 Linux root bootstrap 向 /run/systemd/journal/socket 发单个 ≤512B 非阻塞 Unix datagram，固定 SYSLOG_IDENTIFIER=sanq-install-diagnostic。每个阶段仅首次 ENTER，失败出口一次 BLOCKED；无 traceback/异常原文/环境/配置/协议帧/凭据，无 stdout/stderr 或文件后备、无子进程/重试。Journal 不可用或队列满时 best effort 丢失，不改变原失败处理；ENTER 不是阶段完成，BLOCKED 不是安装或恢复权威。成功的嵌套 manager/host recheck 恢复外层阶段，失败保留最近检查点；被包装的内部异常分类仍可能较粗。
- 阶段覆盖 SUBMIT（材料/API/启动/等待）、TASK_ENTRY、MANAGER_CONTEXT（show/属性缺失/DBus/身份/argv/cgroup/exit/deadline）、TARGET_EXCHANGE、HOST_PREFLIGHT（具体主机观测）、INSTALLATION_INTENT、TEMPORARY_GATES、SAVED_WRITERS、WRITER_FREEZE、RECOVERY_RETENTION、SNAPSHOT_REVIEW、OFFHOST_ACK、TOOL_WRITE、GATE_HANDOVER、APPLICATION_RESTART、POLICY_RESTORE、COMPLETION、STOP_POST。错误原因仅 CONTRACT_REJECTED / IO_ERROR / INTERRUPTED / UNEXPECTED_FAILURE，包装异常可能被归为 CONTRACT_REJECTED；若进程被杀、未进入 Python 或 Journal 不可用，BLOCKED 可能缺失。不可用日志不得推断未执行/成功/可重试。
- Lab 操作者只读观测：`sudo journalctl -t sanq-install-diagnostic --no-pager -o short-iso-precise`；按准确 S/RID、role 和真实 manager invocation/time 相关性检查（submit 位于独立 SSH 进程，不能仅按 unit 查询）；活动 unit 另用 `journalctl -u <exact-unit>`。消息的 S/RID 是经过语法校验的请求身份，不等同来源认证；Journal 的可信 _SYSTEMD_UNIT/_SYSTEMD_INVOCATION_ID/_UID 等 metadata 与原件独立验证，诊断绝不被程序读回作为授权。无日志亦不得重交。
- 回归使用 mock socket/manager、真实离线管道/原件 fixture：限定消息、不格式化异常、权限/路径、非阻塞单次发送、队列满/不可用、去重与嵌套阶段、缺失属性/错误 DBus、quota/单次 submit、目标帧、完整模拟主任务与 StopPost/late containment，未运行新 CI。
- 本地源码/回归候选，尚未运行 R5-B CI。需在 G3 Lab 实测 native journal 接收/限额/非阻塞及运行时开销，真实 systemd 249 run/stop-post、完整正常首装与 G5 后才准入新的生产候选；不重交 R4，D4 完整故障/恢复实演 deferred，restoreProven=false。

## 0L. 2026-12-12 UTC — R5-A Systemd typed empty properties

### R4 现场回执与安全退出

- 正式 S `60686798a5d4ecc2ae42e46841e393d09be197c5`，RID `dd3213cae1ed5231af6bf3c76f0c880d958a4346d6e8525c05ed936a65d3ff61`。Main CI #7930 / Publish #17 成功；五 bootstrap、正式 retain、两精确 grants、真实 Mac TTY 与 3/3 readiness、28/28 Origin、32/32 public 及日志关联通过。APT 升级后受控重启，两个 APT timer 临时暂停；两份保护快照保留，非本轮冻结后快照。用户独立批准一次 submit 与本轮 challenge 快照 Root 创建例外（实际未创建）。
- Mac Attempt 04:31:12.480Z 耐久保存，SHA256 `5f821ad4643c4d678f6dec345ec01b78642a369e23a9bd89eaca166b44be8313`；SSH 04:31:12.747Z 公钥成功、sudo 04:31:13.195Z 执行精确 submit。Systemd invocation `b19aa02e858747b0b6cad34b7d445215` 04:31:24.970Z 启动；04:31:25.198Z main RC1，04:31:25.414Z stop-post RC1，正式 status 身份匹配且 failed；evidence RC1，offhost 空，无 challenge、installation-runs 或 maintenance marker。四原容器 ID/StartedAt/restart=always/health 不变，双锁未占用；旧 Runtime a84b7200 的18文件逐字节一致，九 helper + executor 均不存在。无观察到的 writer freeze、工具替换或迁移。
- 04:45Z 后用户授权安全退出：失败 unit 与 journal 原件保留、两临时 grants 撤销、原 sudo/backup policy 保留、原 Nginx 摘要 `2fbddabdd452e3eb4f902eeefa20fbe5f1db0ec659d869dffc05a11041157d6c` 匹配且维护 worker 排空、原 Clover Dev Tunnel 恢复、APT timers 恢复、Backup/MCP active、3/3本机 readiness 200，用户确认网站可访问；04:47:22Z MCP 独立观察原 Application ff5be8d5、四容器 healthy。未取得完整公网矩阵或 POS/Admin/真实支付与第三方接单复验，不夸大为业务全链验证。保留所有原件、R3/R4 retention 与保护快照，不 reset-failed、不重交旧 RID。

### 缺陷与 R5-A 实现（已合并 dev）

- Ubuntu systemd 249.11-0ubuntu3.23 / CPython3.10.12 / cgroup v2：同一 failed loaded unit 实测 36/41 文本属性，缺 EnvironmentFiles、ExecCondition、ExecStartPre、ExecStartPost、ExecStop；--all 仍无输出。其余静态属性、两个 Exec argv 匹配。GetUnit 返回准确对象；五项 get-property 分别为 `a(sb) 0` 和 `a(sasbttttuii) 0`，查询前后 invocation 不变。旧 active context / loaded historical query 要求全41项，静态合同不兼容已确认；main 的第一实际拒绝点因无原始异常仍需 Lab 活任务复现，不将失败后探测冒充活任务 PASS。
- R5-A 在既有 VM owner 的活动 run/cleanup 与 loaded 历史查询内共用窄补充验证：固定 /usr/bin/busctl --system GetUnit 和五项 get-property 白名单，仅允许精确 unit/对象路径/接口/类型/空数组、原 deadline 内读回同一 show 原文；其余缺失、非空、错误、代次漂移均拒绝。完整属性不额外查询，not-found 历史例外及 Mac/外部/持久合同不变。无新依赖包或交付件；既有系统 busctl 可用性与实际延迟仍须在 Lab 验证。
- 同一调用最多 1 次原 show、1 次 GetUnit、5 次属性、1 次原 show 读回；复用既有 root-only bounded host client、固定环境/无 shell/输出上限和 30s active/20s history deadline，不刷新预算、不执行任何 manager mutation。精确 object path 由受校验 RID 构造，不使用任意返回路径作为 argv。完整 show 不调用 busctl；loaded 历史查询对这五项已显式出现的非空值也拒绝，仍返回原文本观察，不升级为历史成功；原 not-found 的七项缺失规则保持原义。多次查询不是原子快照；原进程身份、cgroup、argv、退出环境和 caller 重验保持。
- 基于 dev@edc2b5ab，本地分支 `fix/runtime-fi-r5a-systemd-typed-properties-20261212`，内部原子修复；活动 run/stop-post、人工/旧认证模式、loaded history 与固定命令白名单、错签名/非空/缺其他属性/换代/截止回归。fixture 的 live PID/state 为合成，五项原始输出形态源于现场；PR #3109 / CI #7931 SUCCESS / merge dev@8cf26bac，未执行真实活任务。Mac 协议、双锁、1800s、固定交付集合、状态权威、权限及失败保持不变。没有新增兼容迁移路径、依赖包/数据库或架构边界变化。
- R5-A 已合并 dev 且 CI 成功，真实活任务未执行。R5-B 阶段诊断与 R5-C 真实 G3 Lab 完整首装/G5 为下一生产前置门禁，需单独实施与现场授权；不以旧生产首用决议绕过已观察故障。D4 全量故障/恢复实演仍 deferred，C1/自建 CPython/R2 暂停不变，restoreProven=false。 R5-B 本地候选见 0M；下一次正式生产须新 S/Kit/RID、独立审批，不修改封存 R4 代码或复用 Attempt。

## 0K. 2026-12-10 UTC — FI-MAC TTY Compatibility

### 现场回执及恢复营业

- 正式 S `0310b396a58ba4287b1e595a5426c7bdb0493fe9` main CI #7924 (48491135364)、publish #16 (48495092121) 成功；新预切换整机快照 available，非冻结后协议快照。五 bootstrap 与正式 retain 通过，真实 RID `21036a40d8c32342097dd2e24badf4e7a72a95e6c72262bcde94a966950da70c`；Kit SHA256 `c5c2b96ba92458e83bbf26ca38d1623a6bbe551bcd5adb10d6cc126a177771b6`。长期 root PAT 已落盘，retain 后 quota 4717、正式提交前 4666，均大于3000；未证真实 systemd 子进程安装链或全流程额度。
- 两精确 grants 激活与冷缓存检查、独立密码 sudo 及 root evidence 可达（无事务 BLOCKED）通过。B1-S5-R3 私有候选封存、Nginx 切换/旧 worker 退出、Clover Dev Tunnel 暂停、MCP 保持；现场3/3本机、28/28 Origin、32/32公网与日志关联，现役四容器健康且未变，未冻结内部 writer。用户确认第三方暂停、无在途订单/支付、POS 停止和独立救援，批准本窗口 Root 人工创建正式快照例外及 sanq-operator 独立只读见证；不扩展为今后授权或最小权限验收。
- 12:02:11Z 起的 Mac 声明窗口内，正式 CLI 未显示 START，返回 BLOCKED_OR_UNKNOWN_NO_RESUBMIT，launchBoundaryReached/localAttemptConsumedOrUnknown/localAttemptDurableObserved 均 false。Root 双锁独立核 manager not-found、无 installation-runs、maintenance 空；Mac attempt 不存在、offhost 空，官方 status not-found。没有本轮正式协议快照、writer freeze、Runtime 替换或 migration。两临时 grants 精确撤销，完整 visudo 与原四份配置摘要、backup 权限一致。
- 用户明确要求恢复营业。操作者报告原两站点链接恢复、原生效 Nginx 摘要 `2fbddabdd452e3eb4f902eeefa20fbe5f1db0ec659d869dffc05a11041157d6c` 匹配、reload active、Clover Dev Tunnel 恢复、MCP active、四容器 healthy/always。公网恢复脚本在首页 HTTP 308（原脚本只接受200）停止，用户另确认网站已可正常访问；不虚报后续三条 HTTP 探测或实际支付/外卖交易已验收。现役应用 ff5be8d5 / Runtime a84b7200 保持，保留 PAT、S/RID、安装材料及历史快照；本轮现场窗口结束，禁止重交。

### 根因与限定修复（本地待审）

- 真机 Darwin CPython 3.14.10：固定模块、profile、Attempt 初始化/绑定、window、target、review、TTY open/nonblocking 全过；实际 /dev/tty 的 KqueueSelector 读/写 register 均 OSError EINVAL。Linux pipe 测试不能覆盖此形态。操作者独立实机 SelectSelector 读/写注册、非阻塞写、准确 TTY-PROBE 换行读取、截止超时均 PASS；第一次读测试到期未收到输入，随后真实读/写/超时完整通过。该独立探针不是修复后正式代码运行或安装证明。
- 基于最新 dev@d66083a9，分支 `fix/runtime-fi-mac-tty-selector-20261210`。仅在既有 sanq_install_manual_live_peer.py 的 _BoundedText._wait 固定选 SelectSelector（无运行时 fallback）。保留所有 guard、共享单调截止、非阻塞 FD/有界 ASCII/128/24KiB、START/READY/WITNESS/APPROVE/REJECT、原件耐久、Attempt、SSH 与 VM 合同。sanq_install_live/sanq_deploy/sanq_deploy_manual 的 DefaultSelector 监听子进程 pipe 或本地 pipe，不在此修复范围；VM/Linux 和暂停 C1 路径不改。
- 新增两项离线回归方法：真实 pty.openpty 双向非阻塞 IO + 模拟 DefaultSelector EINVAL（旧实现应失败），真实 PTY 无输入到期且后续写不得重获预算。原管道/拒绝/超时/三帧回归及现有 CI 3.14.10/default/3.10 不变；CI 为 Linux fixture，非真实 Darwin 运行。无新增依赖、模块/交付件或持久/外部合同，内部原子修复。MCP-workspace 未运行 lint/build/test；等待用户审阅、PR/dev/CI。
- 新客户端修复仍须在真实 Mac 上直接测试修复后的 _BoundedText/_terminal（仅本地，不调用 submit/consume/open_live），然后使用正式可信来源重新准备材料及现场窗口。当前没有独立 Mac 客户端版本准入合同，不以未封存 dev 或手改旧 checkout 绕过旧 S。即使五 bootstrap/17 runtime 内容相同，也不能自动复用跨 S 的 retention/精确 grants；是否可减少下一批重复现场操作，按新正式 source、实际材料合同和现场证据另审。保留1800秒、原双锁及所有不变量；不自动创建新快照/清理旧材料/恢复安装。G5 后置、D4 deferred、C1/自建CPython/R2 暂停不变。

## 0J. 2026-12-10 UTC — FI-GitHub API Readiness

### 现场事实（操作者回执）

- 正式 S `89439bcf2046e48e97eb4f791e0d95200e182efa` main CI #7918 (48311923150) / publish #15 (48320075762) SUCCESS；Mac 真实 Status 及 VM 34/41 原件本地 parser replay（Legacy/Manual）通过；不声称 root Evidence-query/G5 通过。SSH Agent 密钥重新加载后正式客户端通过；上传须复用已匹配 agent 公钥，固定 host key 不变。
- W1 新手动快照 `Sanq-AWS-FI-89439bcf-pre-20261210` available，2026-12-10 04:14:43Z，准确生产实例/60 GiB；非冻结后协议快照。经操作者明确授权、双锁及无引用核验，旧 38d09fa2 bootstrap/旧 f896680e… retention 精确清理；新版七原件独立校验、五 bootstrap 落盘通过。首次 retain 返回 BLOCKED；随后只读诊断证 installations 空、源码及调用/归档通过，未带 GITHUB_TOKEN 的 API 403、remaining=0。临时隐藏输入只读 PAT 后正式 retain RC0，04:46Z 持久 RID `296144ae3e771008f29b36ede0af793076a46960e178536371551af85f4e0e0f` 与独立计算匹配；Kit SHA256 `69a4336d098a587b309aedc99f83f54e2eaa8637959e2e28a715b2ad86ccfdc3`、OLD archive SHA256 `8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84`，四份原件保留。未启用精确 grants/新入口隔离、未创建安装事务、未消耗 attempt、未冻结 writer。现役应用 ff5be8d5 / Runtime a84b7200 保持；不使用整机回滚覆盖营业数据。
- 新缺口不只 retain：首装 submit/run/cleanup/evidence 都重新在线核验，systemd 固定 manager 空 Environment/EnvironmentFiles/PassEnvironment/UnsetEnvironment 且启动隔离 env；日常 application plan/run/migration/start/finalize/rollback 也用同一 API。60/h 匿名不足；认证通常 5000/h，但共享/secondary 限流、过期与网络故障仍可能阻断，不能承诺在线可用。

### 用户批准的最小实现

- 固定 root 持久配置 `/etc/sanq-runtime-auth/github-token`，目录 root:root 0700，普通文件 root:root 0600、单硬链接、有限 ASCII Fine-grained PAT（一个可选 LF）。逐级 FD/NOFOLLOW/权限及身份复验；仅 Linux 固定部署或准确 S bootstrap 的 release_contract.py 读取。VM GET 不接受环境/显式 token 覆盖或匿名回退；拒绝跨仓/非字面路径/写入/重定向，禁用 VM 请求代理环境，保留系统 TLS 校验与 15s 单请求限制。Mac/CI 保留显式/环境认证，Actions seal 仍使用独立写权限工作流 token。未改变 GitHub 来源/CI/双 seal/lineage 新鲜度、任务上下文、权限及双锁合同；不设置全局 systemd 环境。
- 统一 release_contract.github_json 读取入口，所有现有 release callers 不再各自取环境 token。新增 root-only api-preflight（准确 SHA 的真实 commit GET 及 core quota headers，输出非权威 JSON），安装 retain/submit/intent 之前、日常 submit/arm 之前和旧 controller pending 前重新查 quota。暂定首装3000、日常1000剩余额度准入线；不是已测完整上界、额度预留或成功承诺。拒绝过期/低额度/缺字段等，不新增自动等待、重试或恢复。cleanup 不添加额度阈值，仍依赖原在线证据；冻结后的失败仍遵循既有保留/事故合同。暂不引入跨请求持久 cache，不改变 fresh reads；精确请求量、耗时及故障后证据链待真机验收。
- root 凭据写入/轮换是独立操作者动作：建议90天 Fine-grained PAT，仅 sanqin888/sanqinMVP，Contents/Actions/Commit statuses read，Metadata read（自动），其他 no access。到期前至少7天预备新 token；无活动 manager/安装事务时在原两锁控制下检查固定路径，隐藏输入写同目录 root0600独占临时文件、fsync、原子 rename、父目录 fsync；不进入命令行/env/日志/仓库/Kit/应用配置。用新 source 的固定 root CLI 检查 `/usr/bin/python3 -I -S -B /opt/sanq/install-bootstrap/<S>/ops/release/release_contract.py api-preflight --source-sha <S> --operation installation`，安装后对 `/opt/sanq/runtime/ops/release/release_contract.py` 使用 `--operation release` 和准确候选 SHA。仅输出额度/身份，无 token；全套发布 proof 仍由实际 owner 核验。无冻结/活动事务时轮换并核新凭据后吊销旧；恢复主机或怀疑快照泄露应更换并吊销旧 token。应用配置备份只含 .env/docker-compose.yml，现有 recovery payload 固定 allowlist 不纳入此 /etc 文件；AWS **整机快照包含该凭据**，不可声称快照脱敏，权限/保留/恢复时换证须纳入运维。root 等价用户（含 docker 管理权）不由 0600 隔离。
- 当前本地分支 fix/runtime-unified-github-api-auth-20261210，基于 dev@2571cc9d。离线 fixture 测真实临时 FD/权限/链接/更换、认证优先级/redirect/VM只读/CI写入、401/403/429/预算、retain/submit/arm/intent 前阻断；未运行测试或 CI（MCP-workspace 权限限制）。保持现有固定交付集合及 C1/CPython/R2 暂停；完整 D4 deferred。现有 89439bcf 仅保留，不提交；新正式 S 经 CI/用户晋级 main/双 seal 后重新准备 Kit/五源/真实 RID，用户独立批准生产凭据落盘与旧候选清理、新窗口快照和授权。G5 特权查询、实际 systemd run/cleanup 环境、端到端 API 请求量、独立 AWS 创建/见证/业务停写仍 OPEN。

## 0I. 2026-12-09 — FI-Systemd Compatibility

### 生产操作者回执（旧 S，未提交安装）

- 预切换快照 Sanq-AWS-1796791908 available，04:52:14 UTC；自然备份成功。S4-3 权限收缩、S4-4 bootstrap/retain 完成，S4-5 精确授权激活及冷缓存验收通过。旧 S 38d09fa2、RID f896680e4923bdb2280197e80a888c139c7189748e662ae234e57ee19a6ba230 固定，旧材料保留。
- 10:01:19–10:01:21 UTC Nginx 维护候选激活，Clover Dev Tunnel 停止，MCP 保持；旧 worker 退出。本机3条 readiness 200、Origin 28/28、Cloudflare 32/32（3允许/29拒绝）、32条 Origin 日志关联、HTTPS TLS 28/28，未见缓存 HIT。四生产容器健康，原 restart=always，现役应用 ff5be8d5 未变。内部 writer 未冻结；第三方暂停接单和独立救援连接方式仍需确认。
- Mac 固定 S、Python 3.14.10、Host Key、真实 AWS 单盘原件、canonical Target SHA256 0a45ff8a702f57f607fa38915ad6dcdb0f9f28404dd4b2f72049c3bbb12d4537、官方 check-target 通过。真实固定 SSH agent/transport RC=0，Status parser 拒绝。Root 独立观察 not-found、installation-runs 不存在、maintenance 为空；Mac attempt 不存在、offhost 空。未提交、未创建协议快照、未开始 Writer Freeze。
- 已按异常合同撤销两精确 sudoers，原四份配置摘要/完整 visudo 一致，backup 专用 grant 保留，Mac 冷缓存 evidence sudo 返回 password required。用户明确要求网站继续维护并批准双端最小修复及后续新 Runtime S；未授权推送、正式提交、AWS 创建身份或恢复营业。

### 真实平台根因与限定修复（Runtime/Ops 同 owner）

Ubuntu 22.04.5 实际 systemctl 返回 RC=0、LoadState=not-found、ActiveState=inactive、SubState=dead、Transient=no、Type/InvocationID 为空。默认及 --all 均为 Mac 9/11（缺 ExecStart、ExecStopPost）；VM 34/41（另缺 EnvironmentFiles、ExecCondition、ExecStartPost、ExecStartPre、ExecStop）。Mac 旧测试固定生成全字段，VM 历史测试既生成全字段也 mock manager parser，未覆盖此平台形态。Mac 9字段原始文本已取得；VM 仅取得字段缺失矩阵及关键身份值，测试其余属性使用合成 fixture，不声称完整生产原件。

- Mac _manager_fields/_observation 与 VM _installation_query_manager 仅在明确 not-found 下容许各自已确认的可缺属性；出现时必须为空。其余字段完整，拒绝重复/未知字段与矛盾身份状态。完整且一致的旧 not-found 形态仍支持；旧不真实的空 Transient/ActiveState fixture 校正。loaded 全字段、精确 argv/既有匹配条件不变；_installation_task_context、submit/run/cleanup、manager 原始字节重复比较不变。没有伪造 systemctl 响应、没有扩大命令白名单、没有改变历史退出证明或执行权威。
- 内部原子修复，无公共/持久化协议变更，无新 import/依赖、17+Manifest/9 helper/5 bootstrap/3 dropin 清单不变。新增8个测试方法，覆盖缺失/完整形态、缺基础字段、矛盾、loaded缺字段、真实 CLI mock transport、两种 mode 及 VM 现有 owner 原件 fixture 走实际 parser；未执行测试，MCP-workspace 不具备执行权限。现有 CI 的 release offline / 3.10 / Mac 3.14.10 lane 不变。
- 本地分支 fix/runtime-fi-systemd-not-found-compatibility-20261209，dev@76238949；待用户审阅后 PR→dev/CI，用户单独晋级 main 后核新正式 seal、新 Kit/Retention/独立五 bootstrap、精确 grants。旧 S 不得继续首装，不修改/删除其封存材料；新旧 retained 并存须按实际 owner 合同重审。Target 可在身份不变时重新校验使用；新 S/RID 的 offhost/attempt 及现场 gate 重验。保持 1800s、独立 AWS 创建/见证、实际提交与恢复营业另行批准；完整 D4 deferred，C1/自建 CPython/R2 暂停不变。

## 0H. 2026-12-08 — 正式材料验收、权限候选封存及维护窗口交接

### B1-S1/S3：正式 main 封存和 Mac 材料准备 CLOSED

- 用户晋级的精确 S：`38d09fa2f072a1cf4087e6bc312f05a9bcdfb422`，main push [CI #7908](https://github.com/sanqin888/sanqinMVP/actions/runs/47902390417) SUCCESS，随后 [publish-images #14](https://github.com/sanqin888/sanqinMVP/actions/runs/47909981685) SUCCESS（2026-12-07 20:24Z）；迟到 CI 的原因未确认，不再重新晋级。Runtime seal SHA256 `83326d6fea5c7d12d0290da99124eedc71c2a90f48abc28c45e156f90a49610f`，配对镜像 seal API `sha256:d3bd89267a2c22547f623445d357498bc1123ab9ccd2968b5312b00b86fbd3ae` / Web `sha256:63ba699e4bb7d140b6a638857d30466e481792eb6ee35d0922ef4f08543bb9bc`。现役 Runtime source OLD `a84b72007e6b4e82c981101e56c897355757c0ff`，不等于现役应用 `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8`；OLD CI #7085 (37801373887)、publish #9 (37801753900)。
- 操作者 Mac 私有目录 `~/sanq-fi-38d09fa2.RhenrL` 0700；Python 3.14.10；两份 Runtime ZIP、两份 proof ZIP、两份内层 tar.gz 最终六项 shasum OK（proof 初次顺序错误，交换前副本保留）；从准确 Git commit 独立导出的五 bootstrap 摘要全部 OK。原件及候选不要删除、重新打包或从 kit 反向提取充当可信 bootstrap。首次 PACK 通用 BLOCKED，经只读诊断定位 TLS issuer verification code 20；python.org CA 配置后 113 CA、CERT_REQUIRED、hostname verification true、GitHub HTTPS 200，正式 PACK/VERIFY/PLAN 成功。未关闭 TLS、未改源码；临时只读 PAT 不保存到文档或 VM，后续如过期需经批准使用同最小权限凭据。
- 2026-12-08 13:30 EST 操作者回执：`pack=INERT_MATERIALS_WRITTEN`、`verify.sourceAuthenticated=true`、`plan=ARTIFACTS_REVIEWED`；original/latest CI 均 47902390417、publish 47909981685；17 runtime、9 helper、1 bootstrap、3 dropin（连 archive/record 共32 kit成员）。仅 `ops/release/deploy_release.py`、`ops/release/release_contract.py` 改变，requiresAdditionalPlatformReview=[]。installedBaselineObserved=false、requiresHostRecheck=true、readyToInstall=false、canExecute=false、authorizedToMutateProduction=false。
- Mac Kit `sanq-install-kit-38d09fa2f072a1cf4087e6bc312f05a9bcdfb422.tar.gz`，226K、0600，PACK/VERIFY/PLAN/独立 shasum 同一 SHA256 `870f2d486b0a2e2c9b33b6a3100d64d82deac52659a210124714c132e0a968c0`。OLD tar.gz SHA256 `8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84`；OLD/target canonical manifest SHA256 分别 `4d71bf77bbe7452716f31d67c74a8742bf370875724ab79d7c7e5813a28ab67a`、`473f1cecbf690cd6db23c50f79aa43926c0d46f61d1106efdb56ba438e499a21`（canonical 非现场原文件 SHA）。本轮为操作者本地回执，不是 MCP 独立读取 Mac Kit 或生产已安装证明。

五个独立 bootstrap 已核验的原始字节 SHA256（相对于 Mac `bootstrap/`，窗口重验用）：

| 固定文件 | SHA256 |
| --- | --- |
| ops/release/install_minimal_executor.py | `0fd5a0cc27bf2ae96f3e35ae93d62dcd606d27d006ef9a94dc048b5c350d6d9e` |
| ops/release/release_contract.py | `4e8c12a1a2d6ff998a74ad39a200b3263b8ad2d377397448b1416b8e629a424c` |
| ops/runtime/build_bundle.py | `5fc9a6dacc4ee86ca4a7d87c58df8dffb333427d90d5050e95dd4d7d65767223` |
| ops/runtime/versioned_release_contract.py | `988f2c4c1c158a25dadc53db1a0936f04b0e85bcaf1781c06141b9a68fea3637` |
| ops/runtime/runtime_trust.py | `1ce6c7a04dc16b2bf284601ca632359f4dc2fe9765f378fbf594c40400435c30` |

### B1-S4-1：生产现场审计完成，恢复门禁延后

- MCP 2026-12-08 18:48Z：四容器 healthy、Docker/tunnel active、34GiB 可用磁盘；应用仍 ff5be8d5。操作者生产 `sanq-web` / instance ID `i-01a57a5d28c9574cf`，Ubuntu22.04.5、cloud-init 25.2-0ubuntu1~22.04.1、sudo 1.9.9-1ubuntu2.7、OpenSSH 8.9p1；cloud-init done/DataSourceEc2Local。实际 `Distro.write_sudo_rules` 与完整注释规则块包含判断一致；本地合并默认 ubuntu/lock_passwd=true/sudo=[ALL=(ALL) NOPASSWD:ALL]，方案 B 尚缺席。merged_cfg 查询无 system_info；改用实际 util.read_conf_with_confd 取本地配置，不声称 datasource/user-data 全面验证。
- broad grant 唯一已观察来源为 `/etc/sudoers.d/90-cloud-init-users`；保留主 %sudo 管理员与现有 sanq-backup 精确例外。ubuntu P、实际 su 密码挑战返回1000；仍属 docker/lxd，不是低权用户。Mac 与浏览器 SSH 实际来源策略一致（公钥 yes、密码与 keyboard-interactive no、原 CA 路径）；sshd -t PASS，原 CA 指纹与 G3 一致。Mac 固定 known_hosts 与浏览器 root 取证 ED25519 指纹一致 `SHA256:nA41OgQZq4HDT2MOHjZ9maTa7KJHp7quge4mH2TftSI`。不修改 pin、SSH、CA、组、cloud-init 包或平台脚本。浏览器 root UID0 已观察；会话可关闭，窗口重建；不是断网后独立 root 控制面。
- 12-08 08:30:53Z backup service Result=success/0，下一次 12-09 08:30Z。安装/retention/maintenance 目录仍缺席。快照列表有历史手动及每日自动快照；用户明确选择在非营业维护窗口、任何活动权限/组件写入之前创建新手动整机快照。快照详情/准确来源/available/系统盘/独立救援路径重核延期至窗口，不计 PASS；现役完整恢复未实演。该恢复点不同于正式首装冻结后的协议快照，不能替代后者。

### B1-S4-2：惰性候选及原位回退包 CLOSED（已落盘、未激活）

- 操作者明确开始材料准备；仅写入生产 root 私有目录 `/root/sanq-s4-2-cf8spyjt` (0700)。保存 11 原件（主 sudoers、90-cloud-init-users、README、sanq-backup、sshd_config、60-cloudimg-settings.conf、Lightsail CA 公钥、cloud.cfg、05_logging.cfg、90_dpkg.cfg、cloud.cfg.d/README），12 候选，恰好替换一份、增加一份。活动配置11/11 字节、大小、mode、uid/gid 与原件一致，未写生效目录。候选 90-cloud-init-users 保留原官方标头、空行和完整 `# User rules for ubuntu` 块，仅把 `ubuntu ALL=(ALL) NOPASSWD:ALL` 换为 `ubuntu ALL=(ALL:ALL) ALL`，root:root0440，SHA256 `d839670689b90c5cfd36309339b1ba4067d25cff8592d983314a0daf712d5252`；原件 `ce77628b58ced2e80b4edeea9d4654bd4609669fa77c49f39ac7582852c3dd96`。历史文档曾将 d839…称为单行候选，本次实际完整块字节与摘要复核通过，不使用历史描述代替现场证据。
- 新增候选 `etc/cloud/cloud.cfg.d/99-sanq-sudo-password.cfg` root:root0644，沿用实机方案 B（#cloud-config、system_info.default_user: name=ubuntu、lock_passwd=false、sudo: ["ALL=(ALL:ALL) ALL"]），SHA256 `3617cb7d07f492bd88fea70238da79fc4c184fb62918df1c1dccee7d4bccf6de`；单文件 visudo 与完整私有 include 策略 strict parse PASS，活动 visudo PASS；cloud-init 本地合并仅预期字段变化，原配置不变。
- 封存 `preparation-manifest.json` SHA256 `21411987668bedbc6b14720e8eb4b5be0422ddc95145131d6bc494759d2a73cf`；回执 ROLLBACK_MATERIALS_PREPARED / NO_ACTIVE_CONFIG_CHANGED / ACTIVATION_NOT_AUTHORIZED。此为本机材料完整性清单（不是独立离机副本/实际生产回退实演/执行授权）；保留目录，不重复准备。正式窗口前可关闭两会话。

### 下一任务：维护窗口 B1-S4-3 / S4-4 / S4-5 → B1-S5 → D3-C

1. **先预检、停在手动快照门禁。** 重新读最新 dev 合同和固定 S 源；用户确认非营业窗口、准确实例/Region/ARN/盘/现役应用及 Runtime、无不明任务或锁、备份状态及定时冲突；重建浏览器 root A 与独立 Mac ubuntu B（核 pin、密码、源策略），重验原件/候选/manifest 和 Kit/旧归档/五 bootstrap 摘要、固定路径/权限/清单、活动基线不漂移。核独立离线救援路径（历史 G3 磁盘只读演练不代表生产实演）。明确业务写入控制及失败时不自动恢复营业，不能只关闭门店 UI。用户在窗口单独授权后手动创建新生产整机快照，独立查 available、准确来源 ARN/系统盘/Region/时间；保存回执，未通过禁止任何活动权限/组件写入。该预切换恢复点不是协议快照。
2. **S4-3 另批权限切换。** 持续保留 A root；按封存原件与完整规则块审阅同文件系统暂存、root 属主/mode、严格 visudo 与原子替换两目标；先提交持久配置再收缩活动 sudoers（两文件非单事务，失败由 A 回退两项），不修改其余配置，不运行 cloud-init clean/single、重启、强制备份。冷缓存普通 sudo -n id 拒绝、错误密码拒绝、正确密码返回0、新 Mac/浏览器 SSH、完整 sudoers 与 backup 规则不漂移；不得执行真实 backup helper 试错。下一自然备份单独验收，不提前 PASS。失败保留 A、恢复 90 原字节/metadata，撤回仅本轮安装且精确匹配的 B，复核原策略和双通道；A 丢失转独立救援，禁止自动整机回滚覆盖交易。
3. **S4-4 另批 bootstrap/retain。** 按安装合同以独立五源码落地 root-owned /opt/sanq/install-bootstrap/S，精确 SHA 与权限复核，上传 Kit、OLD 原始 archive 至受控路径；使用 Linux 系统 Python -I -S -B 固定 bootstrap 正式 retain，按实际合同与现场重审获得真实 retention，绝不以假 ID 或 Mac plan 代替。不安装组件、不执行 submit、不得自行 main 晋级。
4. **S4-5 另批精确 sudoers。** 仅准确 S/真实 retention，独立 manual-submit 和 evidence-query 候选、完整 visudo、冷缓存正负匹配（不执行真实 submit）、授权窗口与撤销。无 legacy submit/run/cleanup/任意 Python 或宽泛 NOPASSWD。故障/未知不得自动重交。
5. **B1-S5 / D3-C 仍 NO-GO。** 先建立独立业务 ingress/支付/POS/Web/provider/worker 写入控制与维护窗口，审定生产 AWS 快照创建身份（B2 最小权限创建未测试，不继承 Lab Root 授权）、1800s 人工证据预算/真实原件/离机见证；独立审批实际首装，按既定冻结后实时快照及协议，不复用预切换快照。首次安装保持现役应用与 DB、不迁移；按已批准方案 B 后置 G5 真实 plan/status/show-plan/logs（prepare --save 单独审写入），失败时维持外部业务控制并调查，不 apply/rollback/正常发布、不自动恢复营业。完整 D4 隔离故障与 DB/VM 恢复实演 deferred 非 PASS；C1/自建 CPython/R2 暂停不变。

本轮文档同步只记录已发生的操作者/MCP 回执及用户选择，未执行任何新的生产/AWS 操作，不改变安装合同、源码、CI、架构、迁移或正式授权。

## 0G. FI-MAC-1B9D3-B — 现场准入准备（2026-12-07，本地审阅）

D3-A [PR #3097](https://github.com/sanqin888/sanqinMVP/pull/3097) HEAD `e6c7567ef61df80f265b248cd682091c9029f39f`，[CI #7899](https://github.com/sanqin888/sanqinMVP/actions/runs/47837025263) SUCCESS，合并 dev `04cff183eee1d4036e95e8bef051724eb75f4d71`。23 个新增测试方法已进入现有 Linux offline CI，Mac 3.14.10、Release、3.10、Runtime Layout、C1 3.12.15 适用检查均成功。此 SHA 是 dev 源码基线，**不是已封存的可安装 main source SHA**。未进行源码修改或现场写操作。

### B0 — 先在 Mac 无连接预检

**B0_MAC_LOCAL_PREFLIGHT_PASS（操作者回执，2026-12-07 America/Toronto）。** 用户已于 12-05 提交旧 Mac Python 3.14.10、OpenSSH 8.1p1、local-check 和旧人工入口 help 的成功回执；无需重做 11-22 基础 SSH/TTY 历史试验。本日操作者实际执行以下本地观察（不运行 submit-manual，不改 profile，不调用 AWS）：

```sh
git status --short
git rev-parse HEAD
/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14 --version
/bin/sh ops/release/sanq-deploy.sh local-check
/bin/sh ops/release/sanq-install.sh --help
/bin/sh ops/release/sanq-install-manual.sh --help
/bin/sh ops/release/sanq-deploy-manual.sh --help
```

本日 `git status --short` 无输出，HEAD `04cff183eee1d4036e95e8bef051724eb75f4d71`，固定 framework 解释器输出 Python 3.14.10；local-check 返回 `LOCAL_PREFLIGHT_OBSERVED`，x86_64，`directoryFdObserved/isolatedFlagsObserved/nonblockingPipeObserved/releaseClientVersionSupported/sshOptionsParsed=true`，`canExecute/readyToInstall/remoteOperationPerformed/sshConnectionTested=false`。三份 help 均正常输出：只读入口仅 status/check-target/evidence；新增人工首次安装入口仅 submit-manual，明确 ACTIVE、非 dry run；人工日常更新入口保留 status/rollback 等原操作。所有命令返回 shell 提示符、无可见错误；操作者未单独打印各 RC，不捏造 RC=0 回执。真实 Darwin 固定模块加载得到直接 help 输出，非 SSH/特权/持久文件实演。新 shell launcher 为普通 0644 脚本，明确用 /bin/sh，不要求 chmod 或升级系统解释器。help 加载全部固定 sibling 但不连接 SSH、不读私钥、不消耗 attempt slot。真实目标/retention 尚未选定，暂不构造 target.json 或以假的 ID 作真实 check-target；待准确材料确认后使用原只读 check-target。真实 Darwin F_FULLFSYNC/TTY 路径仍未验。

### B1 — 材料与受限 sudo 权限

- 首先明确实验/生产目标、当前 source、目标经过 main CI/镜像/Runtime archive 封存的精确 source、kit/retention、root bootstrap 与原双锁状态。dev SHA 不充当 main 来源；不自行晋级 main、不复制假 helper 或伪造 plan。参考安装合同及既有 pack/verify/plan/retain 入口，所有 root retain/写动作须另批。
- 当前 G3 实验机的密码 sudo/两轮重初始化 PASS 是历史回执；现有 G3 Lab 无完整 Runtime，且当前 Mac key/firewall/profile 不具备直连条件。不得覆盖 Mac 生产 pin 或为重复 G4 开全网 TCP22。真实需要新目标时另批独立 hostkey、精确来源 /32、专用公钥和撤回。
- 两条独立候选由现有 `sanq_install_sudoers.py` 分别以 `--purpose manual-submit` 和 `--purpose evidence`、同一准确 source/retention 渲染。无新代码/通配/正则，不授予 run/cleanup、legacy submit、任意 python 或 shell；两文件分别审查和撤销，建议专用无点文件名 zz-sanq-fi-manual-submit / zz-sanq-fi-evidence，root:root 0440，不改原 cloud-init/backup。只在准确目标、独立 root 救援会话、回退原件、有效密码 sudo、无 broad NOPASSWD、完整 bootstrap 验真后才能单独批准安装。
- 现场用 visudo 核候选与完整生效规则、sudo -l 的命令匹配（不是执行实际 submit）检查准确命令与错 SHA/retention/verb/附加参数拒绝；需排除密码规则/缓存导致误读，冷缓存确认普通免密 id 被拒绝，密码 sudo 可用。另验备份原精确权限不漂移。授权不自动过期、不证明只执行一次，VM namespace/双锁与 Mac attempt 保持。故障/窗口结束按独立 root 通道撤掉写 grant，不杀未知 unit；若需继续只读事故调查，evidence grant 独立限时批准并撤销。撤销后复核完整规则和原备份权限。不得为验证授权而执行写命令。

### B2 — AWS 快照权限与计时

AWS 官方 [Lightsail service authorization](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html)、[resource policy examples](https://docs.aws.amazon.com/lightsail/latest/userguide/security_iam_resource-based-policy-examples.html)、[global IAM conditions](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html) 支持 CreateInstanceSnapshot 绑定具体 Instance ARN（不是实例名或新快照 ARN）。建议维持 sanq-operator MFA 只读见证者，另一单独批准的创建身份只授 lightsail:CreateInstanceSnapshot、指定真实实验实例 ARN、ca-central-1、精确 UTC 起止，MFA 条件要求 true，缺失即拒绝；检查所有生效策略/显式 Deny、CloudShell 实际 MFA context 和服务依赖，不用宽泛允许或 IfExists 放宽。该 action 没有可核的快照名称条件/一次性次数限制，不能宣称 IAM 强制 challenge 名或只创建一次；名称由本轮 VM 协议/人工见证约束，短窗与撤权控制剩余风险。无新增删除、建机、停机、导出或网络权限。本批未得到准确 ARN、创建身份、维护窗口，未生成可直接应用的策略、未调用 AWS。

建议先复用已有 G3 Lab 60 GB 系统盘做一次独立容量级快照计时（另批费用、资源、创建和保留；不触及 Sanq-AWS 或已有快照）。仅证明该样本，不代表生产负载或完整协议；不需要为了此项另建完整 Runtime。记录真实实例 ARN/容量/负载、create request UTC/操作 ID、首次 available UTC、实际等待、创建与只读者身份、三份未经修改的 AWS JSON（sts get-caller-identity、lightsail get-instance、get-instance-snapshot）及在 Mac 私有目录转移/审核耗时。纯计时名称须明确实验用途，不冒充 VM challenge，不向实际安装发送证据。生产或完整联调必须在 VM 真正停写后等本轮新 sanq-runtime-<challenge>，不得用计时快照替代。现有 VM 1800 秒，Mac 保守预算从上一帧写入前起算还包含 VM 前置停写/准备；因此 available <1800 秒本身不足以验收。必须计全流程、留下安全余量、超限 fail closed，不延长计时或复用旧快照。AWS available 非恢复证明。

### B1/B2 实际准入审计 — 2026-12-07（生产只读、未写）

- 生产 MCP 15:37 UTC 只读观测：Docker active、四业务容器 api/web/db/ubereats-worker healthy；API/worker/Web 镜像 SHA `ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8`，GitHub main HEAD `d3a896f32f1db71e49433f9e87bef534e27589bb`，D3-A dev 基线 `04cff183eee1d4036e95e8bef051724eb75f4d71`。main CI #7584 / publish-images #13 与现役镜像对应 CI #7127 / publish-images #10 均 SUCCESS；不证明归档原件已取得、现役 Runtime Manifest source 等于应用镜像 SHA 或备份可恢复。main 上读取新 manual CLI 路径返回 404；目前不能选最新 dev 为可安装 main SHA。MCP 生产 Git 状态来自 GitHub main 而非本地工作树；root 文件、有效 sudoers、真实 backup/Manifest/retention/锁尚未取证。
- 先让操作者分别以只读见证身份获取 G3 Lab 与生产的精确实例 ARN、系统盘及状态；不能拿实验 instance ID 或名称填 ARN。生产 root 独立浏览器通道仅做现行 sudo -V、visudo -c、sudo -l -U ubuntu、passwd -S ubuntu、原 Runtime manifest/安装 bootstrap/retention 目录存在性及属性观察，不输出私钥、环境、数据库或备份内容。不得修改 G3、IAM、SSH 或部署。不因本轮只读权限足够而推断 root 安装就绪。
- 源码审查：bootstrap 必须独立从精确已发布 S 提供固定五文件（install_minimal_executor.py、release_contract.py、build_bundle.py、versioned_release_contract.py、runtime_trust.py），root Linux 系统 Python -I -S -B；_bound_bootstrap_sources 核唯一 S 目录、精确 inventory/FD/原字节等，不能把整个 checkout/kit 解压充当 bootstrap。pack/verify/plan 先惰性审阅，root retain 单独批准并输出真实 retention。只能在新 main 经用户自行控制晋级、精确 CI/publish/seal/归档确认、与现役原 17 差异审阅后生成两条临时候选；本轮不提供假 SHA/retention。
- B2 官方权限复核：CreateInstanceSnapshot 的必需资源类型为 Instance，支持请求/资源标签条件但无专门 snapshot-name 条件；精确 IAM ARN、UTC 区间、RequestedRegion、Bool MFA=true，另外核实际 CloudShell 临时凭据上下文；不采用 BoolIfExists。创建身份与见证身份分开。当前 G3 Lab ARN/状态、创建身份及批准 UTC 区间未收到，先只读获取，待准确范围明确后单独创建一次计时快照（需保留费用决策）；不改现有生产/G3 权限或执行 AWS。本轮不将旧快照视为新计时结果。

### B2-R1 — 真实 AWS 只读取证与系统盘字段兼容阻断（2026-12-07）

操作者通过 sanq-operator IAM 用户的 CloudShell 回执（STS Account/Arn 匹配历史账户；不据 STS 单独证明 MFA）：G3 Lab 与 Sanq-AWS 均 running、ca-central-1a、各一块 60 GB 系统盘、180 IOPS、云端 path=/dev/sda1、attachedTo 精确为各实例名、attachmentState="attached"；两实例 ARN 已独立提供且不同（Lab UUID 前缀 5775cb43、生产 UUID 前缀 7d876fc7；完整 ARN/账户信息不复制入 Git）。这证实容量/实例身份结构，非盘/备份一致性或恢复证明。

**B2_REAL_AWS_METADATA_CONTRACT_BLOCKED**：本次 `--query instance.{...,disks:hardware.disks}` 仅投影外层字段、并未改造 disk；两块实际系统盘对象均缺 `isAttached`。现有 `sanq_install.py:_target_value`、`sanq_install_aws_metadata.py:compare_metadata`（两处）、`install_minimal_executor.py:_installation_snapshot_target` 强制 `isAttached is True`，会拒绝真实材料。AWS [Disk API](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_Disk.html) 将 isAttached 标记非必需，attachmentState 为 deprecated；不能把缺字段伪造成 true 或直接放行所有缺字段。先保存未投影 get-instance 原件、只回传必要盘字段；另用现有只读 G3 SUDO-READY 快照回执核其实际字段，避免仅凭 fixture 推定兼容。进一步核查当前 VM root/device/覆盖原件合同及所有调用者（含 replacement target），禁止把云端 /dev/sda1 直接视为 Linux 父盘设备。

建议另批 **FI-MAC-1B9D3-B2-R1** 受限系统盘 AWS 兼容修复：保持原 isAttached=true 路径、仅对 isAttached 键确实缺席、唯一 isSystemDisk=true、attachmentState 精确 attached、attachedTo 精确匹配已核 ARN 对应实例名且其余字段/盘覆盖不矛盾的实测形态定义窄分支；任何显式 false/null/非布尔、未知/矛盾状态、错误附着者、额外盘均拒绝。同步审 Mac target/metadata/VM target 及历史恢复调用者，使用脱敏真实 shape 正负例、原件字节与摘要不改写、旧协议/权限/等待/双锁不变。不是 AWS 来源认证；VM 本地系统盘独立验证保留。若查出其他真实字段缺口，先报告，不泛化放宽。此为证据接受边界变化，待明确源码授权，未改代码；不得以合成原件或放宽规则绕过。

快照计时的资源范围已明确仅 G3 Lab ARN，仍缺单独创建身份、实际 UTC 时间窗/一次创建费用批准与有效 MFA 条件验证；候选仅 CreateInstanceSnapshot + 精确 Lab ARN + RequestedRegion/MFA/UTC 区间，不触及生产；既有 sanq-operator 保持只读，实际 IAM 安装/快照创建待另行批准。可在上述兼容修复准备期间独立完成容量计时授权，不用计时快照作安装 challenge 证据。

### B2-R1 实施回执（本地待审）

2026-12-07 操作者提供原 get-instance-snapshot 完整回执：G3 SUDO-READY 为 available、60 GB、手动快照、fromAttachedDisks=[]、同一 Lab fromInstanceArn/name、ca-central-1/all、resourceType=InstanceSnapshot；含 supportCode/tags/fromBlueprintId/fromBundleId 及带 +00:00 的 createdAt。现有 snapshot 内容/时间/严格 projection 合同支持这些字段；旧快照不属于当前 challenge，不能复用，也没有产生新的计时或恢复证明。用户明确授权 D3-B2-R1 受限兼容及实际数据形态回归。

**B2_R1_LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / LIVE_NOT_EXECUTED / PRODUCTION_NO-GO。** 基线 dev@04cff183；保留本分支 D3-B 现场准备及 B0 实机回执。全 ops 源码搜索额外发现第四模块 sanq_install_evidence.py（EvidenceReview 构造）也强制 isAttached；四模块共五处检查已纳入同一修复。Mac 复用既有 sanq_install.py 内纯结构 predicate，metadata/evidence 直接复用；D3-A 固定加载顺序已先加载 observer，无新增 sibling/依赖。VM 在既有 install_minimal_executor.py 内镜像同一 predicate，不跨 Mac/root bootstrap 边界、不增加第六 bootstrap 文件。跨端入口实测形态/负例回归防语义漂移。

- 仅当 isAttached 键缺席、isSystemDisk 为原生 true、attachmentState 精确 attached、attachedTo 精确匹配已核实例名、可选 resourceType/location 不冲突时支持所见 AWS 形态；原 isAttached=true 且无 deprecated 字段的正常路径仍支持。显式 false/null/数值/字符串不能走 fallback；显式矛盾 state、错误附着者/region/zone、额外盘拒绝。既有 boolean 路径兼容旧 attachedTo 空字符串（无相反身份声明），新缺字段路径不允许空字符串。原有其他字段、大小、路径、实例/ARN、单盘、原件与摘要、来源/审批和时序验证保留。
- 新增脱敏真实 disk shape fixture（保留 createdAt/180 IOPS/path/attachmentState，替换身份），新跨端测试文件 8 方法；既有 v2 人工批准/索引 ACK、VM 本地系统盘覆盖、历史 replacement target 各新增一方法，共 11 个测试方法。新测试包含原字节 SHA、无 isAttached 注入、旧 boolean 与新 shape 混合比较、冲突/缺失/额外盘、实际快照附加字段及 UTC offset、旧快照拒绝、真实云端 partition label 与独立 Linux 父盘绑定、源实例排除及 v2 双端原件绑定。所有 fixture 为离线模型，非 AWS 实际认证。
- 不修改 snapshot 校验规则、协议版本、旧认证、状态权威、原双锁、事务空间、1800 秒等待、Manifest/九 helper/五 bootstrap 清单、IAM/sudoers 或生产。原 root/storage/历史重审复用既有 VM target validator；Mac/VM 仍不宣称 AWS 来源认证、执行许可或恢复。未进行真实 SSH/AWS/安装、未运行 CI。待用户审阅、推送 PR 到 dev，GitHub Actions 全绿后才记录源码 CI VERIFIED；后续继续 B2 精确 Lab 创建授权及计时，重新以真实未投影 get-instance 原件审阅。禁止自行晋级 main。

### B2-S1 — Lab 快照限时授权与实际计时实施准备（历史候选，实际回执见下）

**B2_R1_SOURCE_CI_VERIFIED / B2_S1_FIELD_PLAN_LOCAL_REVIEW / NO_IAM_CHANGE / SNAPSHOT_NOT_CREATED / PRODUCTION_NO-GO。** [PR #3098](https://github.com/sanqin888/sanqinMVP/pull/3098) head `f06f0a480f0f71e7de050226e8c7e8f553071ff6`， [CI #7901](https://github.com/sanqin888/sanqinMVP/actions/runs/47860558287) SUCCESS，合并 dev `b02e43c80077ed993d2ef48781851bb388fd03bd`。Mac 3.14.10、Release 全量、3.10、Runtime Layout、C1 3.12.15 全部适用检查通过，11 项新增回归纳入现有离线 CI；非生产现场验收。此前 R1 LOCAL/CI_NOT_RUN 为历史状态。

1. **权限候选**：只对真实 G3 Lab（ARN UUID 前缀 5775cb43，完整 ARN 由操作者回执独立填入，不写入仓库）授予 `lightsail:CreateInstanceSnapshot`；不允许生产 ARN（前缀 7d876fc7），不用 Resource=*、lightsail:*、IAM 管理权或 Delete/Stop/CreateInstances 等动作。优先使用已存在非 root MFA 管理身份的独立受限角色会话（或已审阅的独立创建身份），有效权限仅限该创建操作；角色信任限定准确已批准管理身份、MFA 条件，不加长期 access key。sanq-operator 原只读 witness 会话不变，不授予其创建或 AssumeRole 权限。若只能使用现有宽权管理身份，不能称该身份已经受此 Allow 约束；须先决定独立身份及约束方式，不默认 Root。
2. 候选 identity policy 模板（仅审阅，尚未应用；实际 UTC 起止需批准后填写，建议不超过一小时）：

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateOneLabTimingSnapshotWindow",
      "Effect": "Allow",
      "Action": "lightsail:CreateInstanceSnapshot",
      "Resource": "<operator-confirmed exact G3 Lab Instance ARN>",
      "Condition": {
        "StringEquals": {"aws:RequestedRegion": "ca-central-1"},
        "Bool": {"aws:MultiFactorAuthPresent": "true"},
        "DateGreaterThanEquals": {"aws:CurrentTime": "<approved UTC start>"},
        "DateLessThan": {"aws:CurrentTime": "<approved UTC end>"}
      }
    }
  ]
}
```

此前提出的 CreateInstanceSnapshot 资源及条件组合仅为候选；实际官方 action/resource/condition/dependent action 与会话 MFA context 尚未取得独立可核实依据，未应用，不得作为正式授权策略。待独立核对 [Lightsail 权限](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html)、[IAM 条件](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html)。Sid 不具备次数限制语义，IAM Allow 不自动否定其他策略；必须审有效权限、信任、边界、SCP/其他 Allow 及实际会话 MFA 条件（STS get-caller-identity 不显示 MFA）。缺少 MFA context 则拒绝，不能改 IfExists 或去掉条件。创建角色不授只读证据权，另用原 sanq-operator 查询。无实际 IAM 连接或写权限工具。
3. **准入后才计时**：独立见证者保存未投影 STS/GetInstance JSON，核 exact Lab ARN、running、单盘 60 GB、无额外磁盘，核已有快照列表及本轮唯一实验名称不存在；保存创建者 STS/批准时间、权限摘要及创建前 UTC 时间与 elapsed 起点。建议实验名称 SanQ-G3-TIMING-20261207（如已存在则停止另审新名称），不得使用 sanq-runtime-<challenge>。创建会话仅人工发起一次 `AWS_MAX_ATTEMPTS=1 aws lightsail create-instance-snapshot --region ca-central-1 --instance-name SanQ-G3-LAB-20261205 --instance-snapshot-name SanQ-G3-TIMING-20261207 --output json --no-cli-pager`，保留原始响应/RC/UTC；不自动重发。拒绝/超时/未知则只读查准确名称与操作，不推定未执行。使用原见证会话定期查询同名 snapshot，记录首次 available 的真实 UTC/elapsed、原件字节和 digest；不将 create API 返回当作 available。超过 1800 秒记计时超限、保留资源，后续只读观察另记，不重建/删除。另记录 CloudShell 原件转 Mac 私有目录与人工审核耗时，禁止将计时快照提交给安装器。Lab 不是生产等负载或真实停写/安装全链路；即使容量级样本 <1800 秒也不证明实际总预算成立。窗口结束或拒绝/未知撤销临时权限并核撤销回执；保留旧快照和本轮计时快照，未批准删除。不操作 Sanq-AWS。
4. **阻断**：需用户确认准确独立非 root MFA 创建管理身份、一次 G3 实验快照创建/保留费用及 UTC 窗口，随后才能生成实际策略并由用户在 AWS 控制台应用。本批仅文档候选，未应用 IAM、未调用 AWS、未创建/删除资源、不改源码、等待或 gate；B1 可信 main/正式 retention/sudoers 及生产 NO-GO 不变。

### B2-S1 现场容量级计时回执（2026-12-07，操作者报告）

**B2_S1_LAB_SNAPSHOT_TIMING_PASS / INDEPENDENT_READBACK_PENDING / LEAST_PRIVILEGE_CREATE_NOT_TESTED / PRODUCTION_NO-GO。** 用户说明仅有 Root 与 sanq-operator 两账户，明确采用一次 G3 Lab Root 人工创建计时，不新增 IAM 身份或变更现有权限。此前独立受限 IAM 候选保留为未来另审方案，本次不宣称最小权限/MFA 条件执行、自动过期或撤权验收；Root STS 回执只证明操作者报告的身份，不独立证明 MFA。此例外只涉及实验快照容量级计时，不扩展至生产首装/生产快照。

- 操作者提供 Root STS、GetInstance 投影（G3 Lab ARN UUID 前缀 5775cb43、running）、同名 NotFoundException；执行一次 AWS_MAX_ATTEMPTS=1 create-instance-snapshot，实验名称 SanQ-G3-TIMING-20261207，RC=0；两个 Started operation 分别关联 InstanceSnapshot 和 Instance，非两个创建请求。操作 ID 前缀 fe8537d0 / 49c9b122。开始 2026-12-07T16:52:15Z，AWS createdAt 16:52:16.304Z，命令返回 16:52:16Z，报告 available 16:58:04Z（elapsed=349s）。未取得所有轮询行，不能断言 AWS 实际转态时刻；这是从开始到报告 available 的观测耗时。
- 349/1800=19.4%，理论余量 1451 秒（24m11s）；容量级时间样本 PASS，不改变 1800 秒合同，不等同生产停写/真实 challenge/人工见证与离机 ACK 完整预算、恢复证明或受限 IAM 权限验收。保留所有快照。
- 待退出 Root 后使用 sanq-operator 独立只读会话：保存未投影 STS、GetInstance、GetInstanceSnapshot JSON 原件，确认准确本轮实验快照 ARN、来源 ARN/name、60 GB、available、手动创建、无附加盘、时间及区域；记录转移至 Mac 私有目录及实际审核耗时（未测不得填 PASS）。当前仅收到聊天内创建及状态回执，未取得三份原文件/摘要；不伪造材料，不把实验名称用于安装 challenge。完成后再审 B1 可信 main、材料与现场权限；不自行晋级 main 或实施 sudoers/IAM/生产。

**独立只读回执（部分，2026-12-07）**：操作者重新以 sanq-operator IAM 用户返回 STS 与未投影 GetInstance 展示内容。Account/Arn、Lab 名称/ARN、resourceType=Instance、ca-central-1a、running、唯一 60 GB 系统盘、path=/dev/sda1、attachmentState=attached、attachedTo 精确匹配且缺 isAttached，均与 R1 修复接受形态一致；SSH 防火墙仍仅 lightsail-connect，无需改网络。聊天粘贴首部存在额外左花括号，不能视为已验证的原始 JSON 文件。尚未收到本轮 SanQ-G3-TIMING-20261207 的独立 GetInstanceSnapshot 回执或三份原件摘要，独立 readback 与 Mac 转移计时仍 OPEN；不重做快照创建、不复制账号或 IP 等完整身份材料入仓库。

**独立只读快照回执（完成，2026-12-07）**：操作者经 sanq-operator 会话返回本轮完整 GetInstanceSnapshot 展示内容，名称 SanQ-G3-TIMING-20261207、快照 ARN UUID 前缀 cca649c3、来源实例 ARN 前缀 5775cb43 与 G3 Lab 名称精确一致、createdAt=2026-12-07T16:52:16.304000+00:00 与创建响应匹配、available、60 GB、InstanceSnapshot、ca-central-1/all、isFromAutoSnapshot=false、fromAttachedDisks=[]、tags=[]。独立身份/实例/快照人工结构核验 PASS；非程序级 AWS 认证，未获得未经修改的原始文件或验证其摘要。当前状态 **B2_S1_LAB_SNAPSHOT_TIMING_PASS / INDEPENDENT_READBACK_OBSERVED_PASS / MAC_ORIGINAL_TRANSFER_PENDING / LEAST_PRIVILEGE_CREATE_NOT_TESTED / PRODUCTION_NO-GO**。仅剩计时样本的三份原件私有保存、CloudShell 下载到 Mac、摘要核验与人工字段检查计时；建议一次独立只读采集并打包，不重复创建快照、不提交 install challenge、不上传完整 AWS 身份或网络材料至 Git。该计时与已完成的 349s 相加仅供容量级预算估计，非完整生产安装预算验证。

### B2-S1 最终容量级计时回执（2026-12-07，操作者报告）

**B2_S1_CAPACITY_TIMING_CLOSED / INDEPENDENT_READBACK_OBSERVED_PASS / MAC_TRANSFER_CHECKSUM_OBSERVED_PASS / LEAST_PRIVILEGE_CREATE_NOT_TESTED / PRODUCTION_NO-GO。** 操作者在 Mac 原 Terminal 记录 START=17:10:02Z，私有目录 umask 077/mktemp，下载的 sanq-g3-timing.tar.gz 解包后执行 /usr/bin/shasum -a 256 -c SHA256SUMS，三份 sts.json、instance.json、snapshot.json 均 OK；报告 TRANSFER_REVIEW_ELAPSED=95s，END=17:11:36Z。采用操作者实际报告的 elapsed（秒级命令取样与打印时间相差一秒，不改写），不复制用户本地绝对路径、完整原件或身份信息入 Git。此次回执证明操作者报告的下载/解包/摘要一致性；未独立读取 Mac 原件、实际 digest、文件模式或本轮人工逐字段审核动作及 F_FULLFSYNC。此前独立人工字段核查已完成，但不将其假定在 95s 内执行。

- 349s 快照观测 + 95s 原件转移核查 = 444s（7m24s），相对 1800s 占 24.7%，理论剩余 1356s（22m36s）；为分开采样的合计，不是一次真实停写到 ACK 的端到端实测。保持原超时合同；不证明生产负载、全链预算、AWS 来源认证、恢复或最小权限。
- 关闭本次容量级计时与只读回执/传输核查任务，不重复创建 G3 快照。最小权限创建与生产快照授权继续独立未验收，不以实验 Root 操作替代。保留所有快照和私有证据。下一阶段集中 D3-B1：核定 main 发布封存、现役 Runtime 原件、准确 retention、独立 root bootstrap/sudoers 材料及 G5 前置营业控制。真实生产操作需另批；本次仅文档更新。

### D3-B1-S1 — main 发布基线、封存材料及晋级前审计（历史时点，晋级回执见 R1 后）

**B1_S1_RELEASE_BASELINE_AUDITED / FINAL_MAIN_SOURCE_NOT_SEALED / INSTALLED_RUNTIME_SOURCE_UNKNOWN / PRODUCTION_NO-GO。** 沿用未提交的 B2-S1 文档分支，fetch 未观察到 dev 漂移；PR #3098 已合并，dev b02e43c80077ed993d2ef48781851bb388fd03bd 的 push CI #7902（47869876469）SUCCESS。已完整阅读 AGENTS.md 1–680、publish-images.yml、相关 owner/安装/发布合同与源码。仅只读审计，不晋级 main、不写生产、不改运行源码。

- 生产 MCP Docker 观测四容器 healthy；应用镜像 ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8，GitHub main d3a896f32f1db71e49433f9e87bef534e27589bb。不能由应用镜像或 GitHub HEAD 推定现役 /opt/sanq/runtime/runtime-release.json 的 sourceSha。main 尚缺新人工首次安装 CLI。准确新 main S 必须由用户控制晋级，包含 R1 等最新审阅源码并完成该 SHA 的 main push CI、paired release、Runtime archive seal。
- 两个历史正式发布的 commit statuses 均为 success，配对与 archive status 指向同一 publish run；已核 Actions 对应 seal 步骤成功与 artifacts 列表（非 archive 原字节核验）。现役应用 ff5be8d5：CI #7127 / publish #10（38014808965），Runtime artifact 11655820070、proof 11655599872，expires_at=2027-01-08T01:51:52Z；内层原 tar.gz SHA256=fa59e696f10ed1cbe304040aa9b6ba67ea82120b4396a3e27797961aaa977b31。main d3a896f3：CI #7584 / publish #13（40209326632），Runtime artifact 12605182910、proof 12604509599，expires_at=2027-01-23T15:56:49Z；内层原 tar.gz SHA256=4430b5ede2b16d8988ffaf2fb779011615ff4a7628aeab61af681ea3ccb31f15。均 expired=false。Actions ZIP digest 与内层 Runtime tar.gz 的独立 commit status 不同，不能混用。建议操作者在过期前分别下载并私有保留原 Runtime 与 release proof；未下载/未验原字节。真正现役 Runtime 若另有来源，应依据现场 Manifest 查其确切历史 seal/归档，不用这两个归档猜测替代。
- GitHub compare(main...dev) status=diverged，ahead=157/behind=1，merge base 6d855c9fe5b45985a10d3f6c660395a60d3c2a73，返回221文件；main 独有提交 d3a896f3 涉及 C1 Jammy negative workflow、源码、fixtures、测试及文档。须保留该历史且审合并后的准确树，不强推/覆盖或自动恢复暂停研究。比较列表仅见受保护17集合中的 deploy_release.py/release_contract.py 改动；这不是实际旧/新17原件审阅。现役应用 SHA...dev ahead=363/behind=0，返回300文件；应用 SHA...main ahead=207/behind=0，亦返回300文件，均可能截断。尝试逐一读取17成员双端 blob 时工具达到单次调用数量上限，未取得完整比较；不据部分列表放行。正式 installer review_transition 依据两份原归档全17字节比较，仅允许两个既定成员变化，其他变化停审；release._verify_lineage 验精确祖先，不使用250/300预算。deploy_release.verify_runtime_release 的250/300是 Runtime source 与目标应用不同 SHA 的普通兼容 guard，非首次工具安装的提交数限制；verify_exact_candidate 另验 exact main/CI/publish/lineage，不能混淆。
- 已读取版本比较列出的四份现有迁移 SQL：20261013172827_add_checkout_benefits_release_checkpoint（nullable列+索引）、20261015163244_add_pos_terminal_operation_fence（新 enum/table/index）、20261015202242_add_terminal_sandbox_manual_recovery（新表/index）、20261018011820_add_payment_exception_management（四新表/index）；这些已阅 SQL 为 additive-only，未见 DROP/重写历史数据。比较截断、实际数据库迁移历史及完整 schema parity 未核，不能确认全部待应用 SQL 或宣称发布就绪。新 main 发布与实际生产应用更新分离，首次安装保留现役应用/DB；任何后续迁移另按真实计划审阅与授权。未执行 SQL。
- 下一步 B1-S2 先由生产独立可信通道获取实际 Manifest source/hash、17成员权限/摘要及现役备份/锁状态（不输出秘密），确认所需历史归档；同时可由用户保存两个已知历史 artifact，优先 2027-01-08 到期者。最终 S 未经用户晋级和 main seal，无法生成可信 kit/retention 或准确 sudoers。后续仍需独立业务控制、真实生产首装授权及 AWS 创建身份决议。无生产执行。

### D3-B1-S2 — 生产现役 Runtime 只读取证（历史时点，现场回执见下）

**B1_S2_MCP_READONLY_OBSERVED / HOST_ORIGINALS_PENDING / PRODUCTION_NO-GO。** MCP 17:34:31Z 观察生产 uptime 111d17h40、load 0.32/0.30/0.28、内存可用944MiB、swap used507MiB、root FS 58G/25G/34G available/42%、Docker 与 MCP tunnel active、四业务容器 healthy，应用镜像仍 ff5be8d5。仅资源观察，不能替代实际安装空间/备份/恢复 gate。MCP read_file runtime-release.json 实际返回 GitHub 404；其源为 GitHub 而非生产文件系统，不能认定现场 Manifest 缺失。无任意生产终端/文件权限，须操作者通过独立可信现有连接读取。

- MCP 专用只读 DB role 执行单 SELECT：public._prisma_migrations 中 migration_name >= '20261001000000' 的10条记录（未截断），均 finished_at 非空、rolled_back_at 空；最新 20261007022228_accounting_posted_correction_authority 于2026-10-08T02:24:20.759369Z完成。B1-S1四份20261013–18迁移均未出现在此查询结果中；不证明全历史/schema parity 或全部待迁移，首次安装不执行迁移。
- 已核固定 SOURCE_FILES 17、Manifest v1/branch/main/activation=false、字节/权限合同；外部 backup-db.sh(ubuntu:主组0750)、protected-nginx helper(root:root0755)、sanq-backup sudoers(root:root0440)、sanq-backup.service 必须分别与现役归档源一致。只读检查实际 Manifest SHA/17成员摘要及 root ownership、激活 marker、release-state phase/current/previous、.env 元数据（不输出环境值）、固定目录/门禁/retention/锁存在性及 lslocks 观察、backup timer/service 最近结果与本地备份文件元数据；不创建或取得锁、不运行备份、不启动 Runtime helper、不触发 systemd、不输出私钥/令牌/备份内容。文件类型或权限异常仅报告，不自动修复。现场核验不等于正式安装器持锁重审；后续以真实 sourceSha 取得历史封存材料。
- 当前已完成 MCP 范围内的只读采集，尚缺操作者现场 Manifest/文件/备份/权限回执。保留 B1-S1 新 main 尚未封存、B2 最小权限未测试及生产首装 NO-GO。未修改运行源码、IAM、sudoers 或生产状态。

### B1-S2 生产现场回执与真实历史来源（2026-12-07）

**B1_S2_HOST_RUNTIME_OBSERVED_PASS / HISTORICAL_ARCHIVE_AVAILABLE_NOT_VERIFIED / BROAD_SUDO_BLOCKED / APP_STATE_CONTENT_PENDING / PRODUCTION_NO-GO。** 操作者 17:40:33Z 在 sanq-web/ubuntu 提供五组只读回执；Ubuntu22.04.5、系统 Python3.10.12、systemd249.11-0ubuntu3.23、Docker29.2.1、Compose v5.0.2。版本为观察，未执行真实安装器。

- 真实现役 Runtime sourceSha a84b72007e6b4e82c981101e56c897355757c0ff，独立于现役应用 ff5be8d5、main d3a896f3、dev b02e43c8。Manifest 原件报告 SHA256 6f4fe7d6fcd9b819c79d153da297a950f15fd075e6553a530e87206191f40cf9、3289 bytes、root:root0644、单链接；v1、main、productionActivationAuthorized=false、CI37801373887、publish37801753900。对聊天中 Manifest JSON（仅为解析粘贴格式去除 NBSP）与17组实际文件报告程序化逐项核 size+SHA256，17/17一致、均root:root0644单链接。未取得真实文件原字节或执行正式FD/祖先路径持锁检查，不将粘贴 JSON 重建成原件。
- GitHub exact a84b7200 CI #7085 / publish #9 全成功，两个 commit status 同指 publish run37801753900；配对镜像 digest 与 Manifest 完全一致，内层 tar.gz seal sha256:8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84。Runtime artifact11561507619、proof11560264571均未过期，expires_at=2027-01-06T15:33:33Z；应优先保留该真正历史源的原归档及 proof，尚未下载/验证。Actions ZIP digest 不是内层 seal。a84...dev ahead378/behind0、300文件返回截断；不扩大 guard，不以应用镜像代替真实旧源。
- /opt、/opt/sanq、runtime root:root0755；.env ubuntu:ubuntu0600、release-state root:root0600、C4 marker root:root0644且准确 SANQ_BACKUP_LAYOUT_C4_V1。install-bootstrap、deploy-state及其四目录/marker/双锁均报告 ENOENT；lslocks 未显示匹配行（未打印RC），不证明所有活动均空闲。属于首次安装前缺失观察，不自行 mkdir/清锁。release-state 内容和唯一 SANQ_IMAGE_SHA 对照未输出，需独立窄读取核 active/rolled-back、对应 reason/current/previous/UTC；禁止输出其他环境变量。
- sanq-backup.timer active/enabled，最近触发12-07 08:30:34Z，下次12-08 08:30Z；service success/ExecMainStatus0、08:31:37Z结束、inactive（oneshot正常）；12-01至12-07连续七天成功日志。最新本地 DB gzip 4287269 bytes，另有当天 config及nginx归档，backup dir ubuntu0700、uploads ubuntu0755。外部 backup-db.sh ubuntu0750、protected-nginx root0755、sanq-backup sudoers root0440、backup.service root0644均单链接，报告 SHA与对应 Manifest 四成员完全一致。仅证明操作者报告备份执行/外部字节，未解包或检查远端实际对象/恢复，不宣称 restoreProven。
- **生产权限阻断**：visudo -c 全部已列文件 parsed OK，ubuntu 密码状态 P，但 sudo -l -U ubuntu 明确 (ALL:ALL) ALL 与 (ALL) NOPASSWD:ALL，另有固定 backup helper 免密规则。语法成功不等于最小权限；不能假定密码可登录或广权来源已确定（90-cloud-init-users 存在，不凭名称确定）。必须另行批准受限生产 sudo 切换：独立可恢复 root 通道、原规则与回退、定位实际 broad grant 来源、核密码 sudo、保留 backup 精确规则，冷缓存确认任意免密拒绝；不在本次只读任务修改。实验 Root 快照计时不授权生产 Root 快照。B1-S2 现役文件/备份观察完成，应用配置窄回执、实际历史 archive 与权限/正式安装准备仍 OPEN；未执行生产写操作。

### B1-S2 应用状态回执及新增阻断（2026-12-07）

**APP_STATE_OBSERVED / LEGACY_COMPLETION_REASON_BLOCKED / PRODUCTION_NO-GO。** 操作者回执 state schemaVersion=1、phase=active、current=ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8、previous=a84b72007e6b4e82c981101e56c897355757c0ff、updatedAt=2026-10-10T02:13:24.806537+00:00，SANQ_IMAGE_SHA 同 current，亦匹配现役三应用容器标签。但 reason=readiness-verified-after-startup-race，而 install_minimal_executor.py:1339–1340 active 仅接受 readiness-verified；deployment_plan.py:351–352 rollback review 同样严格。全仓 exact legacy reason 搜索无结果，不能推断其历史写入来源/授权。保留原状态，不手改 reason、不扩大 accepted reason 集合或绕过 gate；另审2026-10-10实际历史恢复证据、所有消费点，提出精确兼容或受控状态归一方案，需用户明确授权后再改源码/合同。真实来源 a84...dev ahead378、300 files返回达到上限，普通旧 Runtime 250/300兼容 guard 不适合直接更新到新主线；不能直接切镜像/绕过迁移。main晋级仅由用户控制；建议先完成该兼容审阅/必要CI修复、B1-S2文档交付后再一次性 main 发布封存。发布不等于生产部署；保持现役应用，首次安装与后置G5通过后再按正式发布计划处理数据库迁移、应用更新。无源码或生产操作。

### D3-B1-R1 — 历史 Release State 精确兼容（2026-12-07）

**B1_R1_SOURCE_CI_VERIFIED / MERGED_DEV / NOT_INSTALLED / PRODUCTION_NO-GO。** 用户明确要求开始 R1 并连同前批未提交文档提交远端。核 [C5 启动竞态历史审计](../architecture/c5-startup-readiness-race-2026-10-09.md) 第9–13行：a84b7200 → ff5be8d5 首次 checkout-independent 发布后 HTTP reset，原控制器保留 PENDING；随后四容器 healthy、readiness/public smoke 通过，用户单独批准原子 PENDING→ACTIVE 人工对账且保留 previous，非无人值守发布或 rollback 演练成功。结合本日 root-owned state 回执与镜像/Manifest/环境观察，证实对应历史记录；未取得10月当时独立原始命令日志，不扩大结论。

- 只读兼容属于同 Runtime/Ops owner 的持久状态 expand-contract 读取扩展，唯一旧 state 权威及原字段不变。在已存在五 bootstrap/17成员之一 release_contract.py 增纯 resolved_state_reason_matches，精确接受 active + readiness-verified-after-startup-race + current ff5be8d5全SHA + previous a84b7200全SHA + 原 updatedAt 2026-10-10T02:13:24.806537+00:00；schema/key/当前应用/原件绑定/时效由原调用点继续验证。其他 release 的历史 reason、pending/rolled-back 误用、未知 reason 均拒绝。原正常 active/rolled-back reason 不变。仅安装配置读取与 rollback review 复用；新任务 finalize/status 完成 reason 仍严格 canonical，旧人工对账不能证明新任务成功。保留状态原始字节/摘要，不改生产文件或重写历史。
- 同次发现现有 deploy_release.now_utc() 写 +00:00，但 rollback review/status 使用只接受 Z 的 plan._utc。仅 release-state updatedAt 读取新增 _release_state_utc，复用严格 _utc 处理 Z/准确 +00:00，其他偏移/畸形拒绝；原计划/作业/维护/challenge 时间合同不变，rollback state 时间不得晚于计划。既有 installer 已支持两种 UTC 表示，不改其时间校验。普通 status 不接受历史 reason 为新完成。
- 新增9项测试方法：新 test_legacy_release_state.py 六项（精确 tuple、字段变种、env/rollback方向/摘要/时效、UTC窄解析、重复键、canonical reason）；安装真实临时文件观察/原件不变、完整 rollback review 原件与权限不授、status 真实 writer offset 与 legacy reason 非新完成各一项。MCP 未执行测试；远端验证回执见下节，准确 PR head CI 已成功。四个既有运行模块内改动，17+Manifest/五bootstrap/九helper/三drop-in、250/300 guard、双锁/等待预算及现有写入方式不变。新兼容登记 runtime.legacy-startup-race-state.v1；首次安装/真实新发布后检查 canonical state 和现役/恢复材料历史读取需求，另行授权退出，不为删除兼容改旧快照或原件。B2-S1计时已关闭、历史源 a84归档仍需验原件、广泛 sudo 阻断、正式 main 尚未封存及 G5/生产授权保持。

### D3-B1-R1 远端交付及 main 发布事件缺失（2026-12-07）

**B1_R1_SOURCE_CI_VERIFIED / MAIN_PUSH_CI_IN_PROGRESS / FINAL_MAIN_SOURCE_NOT_SEALED / PRODUCTION_NO-GO。** 本节取代前文对应历史时点的 LOCAL/CI_PENDING、分支分叉、应用状态待补等状态，不替换现场原件。

- [PR #3099](https://github.com/sanqin888/sanqinMVP/pull/3099) 准确 head `318367ffcebf565551a3b7e76f345abec4528837`，[CI #7903](https://github.com/sanqin888/sanqinMVP/actions/runs/47884987718) SUCCESS：ci-change-scope、api-static、api-tests、ops-checks、api-checks、build-test(api) 成功，其余4作业按范围跳过。ops-checks 的 Mac 3.14.10、Release 默认及3.10、Runtime Layout、C1 3.12.15 全部适用步骤成功；9个新增方法已纳入现有测试发现范围，无 CI 修复。用户完成合并 dev `3604ac05719174177432afd8e9dc00f0fb9153ec`，push [CI #7904](https://github.com/sanqin888/sanqinMVP/actions/runs/47893622566) SUCCESS。旧 #7905 PR run cancelled，不代替最终验证。
- 用户将 main 合入 dev `5c944cc56bb68d738fcf19d7e7008dbe0e30d670`，保留先前 main 独有历史；push [CI #7906](https://github.com/sanqin888/sanqinMVP/actions/runs/47893718873) 与晋级 PR [CI #7907](https://github.com/sanqin888/sanqinMVP/actions/runs/47893727748) SUCCESS。用户通过 [PR #3100](https://github.com/sanqin888/sanqinMVP/pull/3100) 于19:29:37Z合并 main `38d09fa2f072a1cf4087e6bc312f05a9bcdfb422`；compare main...dev 为 behind1/ahead0、0文件差异，用户界面亦显示无可比较内容。上述成功均不等于最终 main push CI。
- 初次复查该 main SHA 的 Actions 查询无运行记录、commit statuses 为空；此前独立 push/workflow_run 查询亦无记录。用户截图证实 Actions 全局允许、ci 菜单为 Disable workflow（已启用），非可见配置禁用。现行 ci.yml 监听 dev/main push及PR，change_scope.py 对 main push 强制全 lane；publish-images.yml 只接成功的同仓 main push ci 完成事件。尚无运行/失败日志可归因，不能断言平台丢失事件、配额或配置错误。不得用 dev/PR 的 CI、跳过门禁或手工 GHCR 标签代替正式 seal。
- 用户批准文档远端交付时再次查询，原 main SHA 已出现 [push CI #7908](https://github.com/sanqin888/sanqinMVP/actions/runs/47902390417)，状态 in_progress；已观察多个实际作业 success、ops-checks 尚在运行，commit statuses 仍空。先前事件缺失为历史观察，现已出现运行，不推断平台故障原因。文档仍按授权走 dev PR/CI；原 main 不再为重触发而晋级，先等待准确 SHA 的全量 CI、publish、双 seal 实际结果，再决定新 S。若 CI/发布失败按实际日志处理，不连续制造提交、不修改工作流、权限或发布条件。本次未主动触发发布、未改源码、未操作生产。

### B1-S3 正式安装材料准备清单（未执行）

| Gate | 必需原件及检查 | 当前结果 |
| --- | --- | --- |
| 旧源 | Publish #9（37801753900）的 a84b7200 原始 tar.gz 与 release proof；内层 SHA256 8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84；与现场17成员及 Manifest 核对 | 已知 seal，原件待取验；2027-01-06T15:33:33Z到期 |
| 新源 S | 准确 main SHA、main push 全量成功 CI、同 SHA 的可信 publish、API/Web 配对 seal、独立 Runtime archive seal、未修改的内层原归档及 proof | 原 main@38d09fa2 CI #7908 运行中，尚未选定可安装 S |
| 独立 bootstrap | 按准确 S 审阅五个固定源：install_minimal_executor.py、release_contract.py、build_bundle.py、versioned_release_contract.py、runtime_trust.py；来源/字节独立固定，不执行 kit 内未验代码 | PENDING |
| 惰性 kit | 既有 pack/verify/plan（非 root、私有目录）重核精确 Git 对象和原归档；32成员＝原归档1、源码27（17+9+bootstrap入口）、固定模板3、delivery.json 1；独立核 kit SHA 与全17旧新字节差异 | PENDING |
| 过渡范围 | 只接受既定 deploy_release.py/release_contract.py 变更；其他变化 NEEDS_PLATFORM_REVIEW，停止另审，不用截断 compare 代替原件 | PENDING |
| B1-S4 | 独立 root 通道、撤除广泛免密 sudo、保留固定 backup 权限；经批准后准确 S bootstrap 落地、retain 真实 retention、精确 submit/evidence sudoers 及撤销回执 | OPEN；无现场写授权 |
| B1-S5/G5 | 安装成功会恢复原应用及策略、清 marker，须有独立业务/外部写入控制与同窗真实 plan/status 检查 | OPEN；无可验证控制即停止 |

当前可先保留历史原归档，不必再创建 Lab 快照；没有可信新 S 不生成假 retention、不运行生产 bootstrap/submit。首次安装不更新应用镜像、不执行 SQL，现役 Runtime a84b7200、应用 ff5be8d5 保持；应用更新及完整迁移审阅后置独立授权。

### B3 — 用户明确选择方案 B（2026-12-07）

**USER_APPROVED_G5_POST_INSTALL_PRE_OPERATION / D4_FULL_ISOLATED_VALIDATION_DEFERRED / PRODUCTION_NO-GO。** 用户明确“采用方案B，继续 D3-B1/B2”。批准将依赖实际已安装 Runtime 的 G5 正式 plan/status 验证放在生产首次安装后、营业恢复/正常发布前的同一维护窗口；不再要求前置建设完整非生产 Runtime。10-31 完整隔离故障/VM 与数据库恢复实演后置决议保持，未执行不记 PASS。此决定不批准 main 晋级、生产 sudo 切换、root bootstrap/retain、IAM 变更、真实提交或恢复。

**重要实际边界**：现有 _complete_installation 明确 _verify_application=True / _restore_policies=True / _complete_installation=True，成功路径先启动原应用、恢复 restart policy，最后清 marker；不能声称 G5 尚未完成时原安装 marker 自动阻断营业。方案 B 需在维护窗口另行明确核实既有外部营业/流量及外部写入控制的能力（包括 POS/Web/worker/provider 回调等，不能把仅关门等同技术停写），准备同一窗口 G5 真实 plan（prepare --save 是留存写操作，另批目标与权限；不得用假 plan 或为验证执行 apply），以及失败后的受审事故处置和停止恢复营业条件。若无可验证的独立业务准入控制，停止报告缺口，不自行增加新门禁/改 installer。无自动重交、自动清 marker、自动恢复或擅自重启；G5 失败也不假定 VM 原冻结仍在。先完成 B1/B2 再审实际执行窗口。

### B3 历史方案比较（保留原审阅记录）

重新阅读 2026-10-31 用户决议（Runtime最小执行器Mac入口.md、GHCR发布与Runtime状态.md）：生产首用验证、完整隔离故障与 VM/DB 恢复后置；12-05 G5 文档则明确正式已安装 Runtime 客户端 E2E 是生产前门禁，需要完整真实 plan ID，空 G3 Lab 无法提供。**两者不能机械合并成“全部隔离测试已获前置授权”或“G5 已获后置授权”**。保留 10-31 后置项目，不重开完整 D4；单独请用户决定 G5 正式 status 验证顺序。A 保留 G5 前置：只建设完成正式 status 所需的最小真实非生产 Runtime（非全 D4），必须另批成本、隔离、可信材料与真实 plan。B 沿生产首用方向：明确批准将 G5 中依赖已安装 Runtime 的真实 plan/status 部分放在同一维护窗口安装后、营业恢复/正常发布前执行，首装前仍完成 Mac/真实 SSH/身份/备份/权限/材料与快照门禁，风险为第一次完整客户端联调在生产发生；失败保持冻结/原事故处置，不得因时间压力恢复营业。B 是对 12-05 门禁顺序的明确变更，不自行采纳。本轮只完成文档准备；建议先 B0 本地预检，再确认 B1/B2 非生产权限和 G5 决策。生产首次安装仍 NO-GO。

## 0F. FI-MAC-1B9D3-A — 独立公共入口本地实现（历史记录，PR #3097 已合并）

基线：PR #3096 / CI #7897 SUCCESS / dev `443f49060b1dd4880cd92a9c3d94840e63ddda99`。用户明确批准 D3-A 公开 Mac 入口、固定隔离模块加载、启动前耐久尝试记录、结果核对及离线测试。仅本地源码；现场权限、IAM、真实 SSH/AWS/生产均不获准。

**D3A_LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / MANUAL_PUBLIC_ENTRY_AUTHORED / LIVE_NOT_EXECUTED / PRODUCTION_NO-GO。**

- 新增 `ops/release/sanq-install-manual.sh`、`sanq_install_manual_cli.py`，仅公开 `submit-manual --source-sha ... --retention-id ... --offhost-directory ... --window-start-utc ... --window-end-utc ...`。这是活动安装入口，不是演练命令或权限授权。使用既有 CPython 3.14 framework 和 `-I -S -B -X pycache_prefix=/dev/null`；活动入口要求非 root Darwin CPython 3.14。只读 `sanq-install.sh` 与日常 `sanq-deploy-manual.sh` 未改，不支持旧入口 submit/任意命令/自动批准。仅 `--help` 可在无现场授权时用于未来不连接预检；当前未执行。
- 公开 adapter 固定 sibling 清单及加载顺序（含原 observer 自己加载的 transport 作为唯一共享实例），拒绝已预载同名模块、异常 sibling 路径，验证 Review/EvidenceReview/transport 模块引用一致；不修改 sys.path，不采用 cwd/PYTHONPATH 或第三方依赖。隔离不是可信源码签名；现场仍核干净、受审阅的 checkout。
- 新增 `sanq_install_attempt.py`，同一操作者 home 固定 `~/.sanq-install-attempts/<retention-id>.json`，不随 source、窗口或离机目录变化而重开 slot。START 确认后、任何 SSH child 之前才创建，0700 目录、0600 单链接 create-only、文件/目录/父目录 fsync、Darwin F_FULLFSYNC、精确字节/身份读回；绑定 source/retention/target digest/实例 ARN/hostkey/离机目录/UTC 窗口/本地记录时间。拒绝覆盖、链接、与 profile/attempt 目录重叠、离机目录替换；未知/部分文件保留，无删除/重置 API。既有 slot 阻断新的进程。即使 SSH 从未实际启动，已经写入的 slot 也不自动释放。若在写 slot 前已失败则没有远端 launch；本地失败不证明历史任务不存在。删除、不同账户/Mac、文件系统回滚、同权限恶意进程均不在保证内；VM 仍是唯一事务权威。
- D2 peer 要求同一 Attempt，在 START 后消耗，原 live.open_live 增量 private before_launch 回调仅用于人工路径；在 SSH agent 选定之后、Popen 之前再核原 target 字节、profile、attempt 文件及目录身份和原 preflight/UTC 截止，不刷新预算。旧认证 open_live 原调用保持不变。没有变更 VM 安装器、双锁、事务空间、1800 秒/64 KiB/32 KiB。
- 只有同一轮完整 SSH exit-zero 观察、phase 3/ACK digest/安装身份匹配后，才独立执行既有固定 `installation-evidence-query`，要求 v2 人工 admissionMode、source/retention/installationId 和原严格非权威字段符合，前后复核本地 attempt/目标。查询授权与提交独立；没有 evidence grant、原件查询失败/冲突、信号等均输出 BLOCKED_OR_UNKNOWN_NO_RESUBMIT。成功输出 SSH_EXIT_AND_PRIVILEGED_ORIGINALS_MATCHED（RC0 仅表示两种观察匹配），不证明历史 clean exit、安装成功或恢复；VM 原查询不提供全部跨端 digest/独立恢复证明，不夸大核验范围。没有自动重交、自动恢复或执行失败后的远端修改；失败后人工核同一 source/retention 的 status/evidence。
- 新增 `test_sanq_deploy_install_manual_cli.py` 23 个测试方法：真实隔离 Python subprocess help/模块实例/cwd/PYTHONPATH、非法参数/非 Mac、耐久与复用/链接/fsync/篡改、START 拒绝、launch 前目标/过期/agent 顺序、只读 v2 回执/未知/信号；活动路径全部模型化，未执行实际测试。MCP-workspace 只做静态审阅，CI 待授权推送。
- D3-B/C 的真实 Mac/Darwin 耐久及 TTY、精确 sudoers/IAM、60 GiB 时间、隔离完整 Runtime/G5 与恢复验收依旧 OPEN。任何现场安装需另行明确授权。

## 0E. FI-MAC-1B9D3 — 公共入口与现场准入审计（历史设计记录）

基线：[PR #3096](https://github.com/sanqin888/sanqinMVP/pull/3096) HEAD `9a44682f63561bd2d2499ec914f9d2f17eec4c20`，[CI #7897](https://github.com/sanqin888/sanqinMVP/actions/runs/47599417114) SUCCESS，squash merge `dev@443f49060b1dd4880cd92a9c3d94840e63ddda99`。Mac 3.14.10 Linux fixtures、完整 Release、3.10、Runtime Layout、C1 3.12.15 和必需汇总均通过。D2 SOURCE/CI VERIFIED，不是实际 Mac/VM/AWS 或生产验收。

### D3-A：公共 Mac 入口（新权限合同，待明确源码授权）

1. 现有 `sanq-install.sh` 固定 Python 3.14 framework、`-I -S -B -X pycache_prefix=/dev/null`；`sanq_install.py:_operation/main` 仍只读 status/check-target/evidence。D2 私有 `run_manual_session` 已有 START/READY/WITNESS/APPROVE/REJECT、固定目标、SSH 单会话与三帧，但是真正会推进 root 安装。推荐新增独立 Mac launcher `sanq-install-manual.sh` + 小型 public adapter，唯一变更命令 `submit-manual`，保留既有只读 launcher 和旧认证路径不变。参数限精确 source SHA、retention ID、私有离机目录、canonical UTC 维护窗口起止；不接受任意 host/SSH 命令、通用 mode flag、原始 reply/ACK、自动批准、自动恢复或重试。备选：扩展原 sanq-install.sh；入口更少，但改变已经明确的只读合同；继续私有无 CLI 则不能完成可操作的正式客户端。推荐独立 launcher，沿用同一 Runtime/Ops owner，无新增 VM helper/服务。
2. 实查 `sanq_install_manual_live_peer.py:15–20`、live/evidence/offhost/admission 等使用普通 sibling import，当前 Linux unittest discovery 会添加搜索路径，不能证明真实 `-I -S` 可加载。现有 sanq_install.py 与 sanq_deploy_manual.py 各用固定 `spec_from_file_location` 读 transport，可能造成两个 ClientError/ClientInterrupted 类身份。D3-A 要用明确固定 sibling 清单/加载顺序、统一模块实例（含共享 transport、Review、EvidenceReview），不开放任意 sys.path/PYTHONPATH，不使用 cwd 或第三方包；处理懒 import 与循环引用；核对模块 __file__、隔离 flags，错误或信号都 fail closed。Mac checkout 仍必须由操作者核对可信来源/干净 HEAD，固定加载不等于独立源码签名。
3. 保持原受保护三文件 `~/.sanq-deploy` profile、固定 `~/sanq-install-target.json` 与 SSH hostkey；独立离机目录不能塞入 profile。建议补充本机固定私有 attempt 日志（例如独立 `~/.sanq-install-attempts`，0700、固定 retention 文件名、0600 create-only/fsync/readback），在 START 后、SSH Popen 前记录 source/retention/target digest/窗口/离机目录绑定，失败留存，未知结果不自动复用。D2 manual_live_attempted 只是同一 Review 的内存保护，新进程会重建 Review；本地 attempt 日志是保守防误重提，不是 VM 任务权威、不可删除重置或绕过原双锁/事务门禁；不同 Mac/账户或磁盘回滚不在保证内。该额外本地持久合同也须批准。启动前最后检查窗口/target（SSH agent 获取可能耗时），不能以 START 时有效代替 launch 时有效。窗口、TTY、目录、权限不符时不启动。
4. 输出区分未启动、已经尝试/UNKNOWN、SSH exit 观察与独立 root evidence 结构核验；仅同一身份的 status/evidence 固定只读查询（另行授权精确 evidence grant），不把 transport RC0、预清 completion 或 manager 已回收推导为历史 clean exit、安装成功或恢复证明。D2 evidence query 仍返回 installationComplete=false/managerHistoricalCleanExitProven=false；不得为 UI 简洁改成 true。对结果缺失/冲突、信号、超时或不完整帧，保留原件并提示人工查同一任务，绝不自动再提交。
5. 测试以现有 CI 3.14.10、默认/3.10、Runtime/C1 为准；新增真实隔离 Python subprocess 的 help/非执行入口/恶意 cwd 与 PYTHONPATH、固定模块身份、参数拒绝、窗口过期、失败前后 attempt 原件、信号和未知状态 fixture；所有活动路径 mock/local pipe，不实际 SSH/AWS/systemd，不安装 sudoers。旧 read-only launcher 的禁 submit 测试继续保留。无新外部依赖；不改 VM 交付 Manifest/九 helper/双锁/1800 秒/64 KiB/32 KiB。

### D3-B：独立现场权限与快照（待另行现场授权）

- G3 A+D 实验已有 cloud-init 26.1 两次重初始化 sudoers SHA 稳定、密码 sudo、冷缓存免密拒绝；同 CA 指令重复风险有限接受，跨实例新候选 SHA 单项 WAIVED 非 PASS。生产 G3/G4/G5 NO-GO 未解除。新候选的真实 root/SSH/备份、来源特定 sshd、独立 hostkey pin、回退材料仍需按现场门禁核实。
- 独立精确 sudoers 候选仅绑定固定 root bootstrap/source/retention 的 `installation-manual-submit`，另一个独立 evidence-query 只读规则；不要授予 run/cleanup、通配 root、免密全量或改写 cloud-init 平台规则。先独立管理通道/救援与原件回退就绪，再审整份 sudo 策略与候选、目标准确授权及负向匹配、撤销后拒绝，保留密码 sudo 和浏览器 SSH。精确 sudoers 规则持续有效至撤销，并不是自动过期的一次性 token；维护结束/未知状态也需明确撤权且不停止未证实的 manager 任务。这里只审方案，不安装规则或更改生产。
- 已有 `sanq-operator` MFA/STS/Lightsail 只读操作者回执；快照创建权限未批准。先独立审有界创建权限、目标账号/区域/实例、时间窗及撤权，不导出凭据、不用旧快照代替新 challenge。非生产同类容量及负载的计时应包含 CloudShell 手动操作、available、原件转移/审核和 SSH 回复，记录 VM 实际 send/receive 与 Mac 保守剩余预算。60 GiB 真实时长未知；超限停止，若不可满足另行审设计，不能默改 1800 秒。快照 available 不证明数据一致性或可恢复。

### D3-C：非生产端到端与 G5 收口（待独立实验授权）

- G3 实验机及两份快照仅有 sudo/平台用途，没有完整业务 Runtime/真实 plan ID。禁止复制假 helper/伪造 plan 来通过 G5；先只读核实隔离环境、源码/目标 archive、数据库/compose/systemd/备份与真实业务依赖，使用非生产配置/测试数据并隔离支付/外卖/邮件等真实外部副作用。推荐另行批准建设完整可丢弃非生产环境，或在确认现有 G3 实验资产用途完结、备份及影响后另批复用。不能以生产首次安装当作原定生产前验收。若要改 G5 顺序，须单独报告影响并明确风险接受。
- 验收次序：真实 Mac 隔离 launcher/help 与非写预检；固定 SSH/TTY、密码 sudo 与精确 grant 正负例；受控首装三帧、实际离机六类原件与索引、故障冻结/断连观察；同一任务原始证据核对、服务/应用实际状态和正式 `sanq-deploy-manual.sh status` 对真实 plan ID 的端到端；独立恢复演练及权限撤销。生产首装/G3 sudo 切换/正常 Runtime 发布各自需明确授权，不由 CI 或试验通过自动启动。

本批只记录审计及推荐方案。D3-A 是新的公开权限/本地防重合同，D3-B/C 涉及现场操作；均待独立明确授权。当前 **D2_SOURCE_CI_VERIFIED / D3_DESIGN_LOCAL_REVIEW / PUBLIC_SUBMIT_DISABLED / LIVE_NOT_EXECUTED / PRODUCTION_NO-GO**。

## 0D. FI-MAC-1B9D2 — 已授权的本地源码交付（历史记录，PR #3096 已合并）

基线：PR #3095 / CI #7895 SUCCESS / dev `f736d335f63a307fa6582e3f4a7dac9086243a7e`。用户明确授权 D2 独立 VM 人工操作身份、manager/原件绑定、历史/失败处置、Mac 私有 Live 和统一预算；只允许本地源码及离线测试。

**D2_LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / PUBLIC_SUBMIT_DISABLED / LIVE_NOT_EXECUTED / PRODUCTION_NO-GO。**

- VM 精确新增 `installation-manual-submit/run/cleanup` 三个操作；复用原 source bootstrap 验证、retention 对应 unit、事务空间、双锁、安装 owner 与失败停写。旧 submit/run/cleanup 不接受 manual evidence，也没有可选的公开 mode flag。独立人工 submit 的候选 sudoers 只渲染，不安装；不能授予 run/cleanup 给 Mac。
- manager 同时核对 ExecStart、ExecStopPost、实际 cgroup/cmdline、InvocationID；task-originals v2 额外绑定 admissionMode，原 v1 保持原格式，禁止混合。人工 run 仅接收 v2，源及 retention 从当前原件推导，继续使用原件、恢复、停写及 tool-write gate。历史和 cleanup 使用同一 generation 与模式，历史仅观察；失败继续原 original-writer containment，不重启或重试。
- Mac 新私有 peer：确认独立维护窗口与 START 原件身份后，使用独立精确 SSH 操作；接到 VM challenge 后提示人工准备三个原件、READY、WITNESS、APPROVE/REJECT。复用 D1 原始 bytes 持久化、C v2 和原第三帧 ACK；实际写入前再次读取决定、四份材料和索引原件。人工输入采用非阻塞 FD/select，所有检查共享每帧截止；第二帧从上一次写入开始保守计时，不刷新为新的 1800 秒。VM 接收时间仍由 VM 独立判定。
- Mac 只读 status/evidence 可识别 v2，不增加公开 submit；SSH exit=0 不作为安装成功证据。关闭本地子进程不代表取消独立 manager unit。任何失败停止本地会话、保留已写原件，不猜测远端状态或自动重交。
- 新增两个离线测试文件，覆盖精确操作与历史配对、v1/v2 原件隔离、真实本地 pipe 三帧、超时/拒绝、完整 VM 模型及 stop-post。这里只编写并静态审阅，未执行测试；待用户批准后交由现有 CI 执行。
- 限制：Mac 保守预算可能因 VM 准备耗时或时钟偏差而提前拒绝；普通文件 IO/fsync 等系统调用不能保证即时中断，只能返回后再检查截止；离线模型不能证明 macOS TTY、真实 systemd/SSH、AWS 来源、60 GiB snapshot 时长、灾备恢复或现场 sudoers。D3 仍须独立审批、现场验证、操作窗口及回退计划；本阶段未实际执行 AWS、SSH、VM 安装、sudoers 或生产操作。

## 0C. FI-MAC-1B9D2 — 活动准入与时序接线审计（历史设计记录）

[PR #3095](https://github.com/sanqin888/sanqinMVP/pull/3095) HEAD `dd171f12cf8424886e2997b034a9931229bdf7fc`、[CI #7895](https://github.com/sanqin888/sanqinMVP/actions/runs/47591991385) SUCCESS、squash 合并 `dev@f736d335f63a307fa6582e3f4a7dac9086243a7e`。D1 SOURCE/CI VERIFIED，非 macOS 真机验证。以下是待批准方案，不是已实现或已授权的活操作。

### 受控准入：推荐独立精确操作，而非回复开关

- 现有 `_installation_task_submit_args` 生成固定 systemd transient oneshot，run/cleanup argv、实际 /proc cmdline、cgroup、InvocationID、root 身份、双锁、bootstrap/source 都是已有门禁；`_installation_task_entry` -> `_complete_installation` -> `_observe_installed_runtime` -> snapshot/ACK -> tool write 是真实写路径。C 的拒绝点在 snapshot-review 持久化前，不能直接删除或按回复版本开启。
- 建议最小独立 VM 精确操作 `installation-manual-submit`，及与其对应的 `installation-manual-run` / `installation-manual-cleanup`；旧三 verb、原 argv、旧 sudoers grant 均维持原认证 v1，拒绝 v2。新 submit 仅在单独授权的精确 source/retention root 操作内接受人工模式；无通用 --allow-manual、环境变量、自报 JSON 或历史文件恢复授权。Mac 仅新增受限私有 caller，仍无公开 submit。D2 可提供未安装的独立 sudoers 候选渲染及隔离 fixture，但 D3 才审定/安装任何现场权限。无需新 VM helper、服务或依赖。
- 同一 retention unit 名、原 transaction namespace 和两把锁仍共享；不新建平行 task namespace 或平行安装 owner。复用 source check、 manager context、task entry、安装/恢复 owner，模式必须贯穿精确 run/cleanup argv 与 live generation 检查；人工操作只接受 v2，旧操作只接受 v1，不自动降级。只由已检查的 root task context 选择分支；在快照校验前和工具写入前再次绑定同一 generation/intent/source/retention；未知或不匹配 fail closed。
- 真实消费者：`_installation_record_intent` 内 task context 重查（约 2768–2785）、`_installation_task_originals_bytes/match`（6940–6972）、失败 stop-post（7137、7192）、`_installation_task_entry`（7309–7397）、`_installation_query_manager`（7498–7531）及 `_installation_evidence_readonly`（7572–7603）均有旧固定角色/精确字段假设。新模式如进入真实 owner，须同步增量扩展原 task-originals v2 记录，绑定独立 mode；旧 v1 字节/字段保持，cleanup 只能核对同一 mode/generation 与原件，历史只读重算不得选择活模式或赋权。审阅 completion/clean exit/未知失败前后及 Mac status 的所有消费点；不允许新增模式导致 stop-post 跳过原有安全处置。
- 备选：root 私有激活记录（额外文件、准入生命周期、重放/撤销、mode 贯通复杂度）；直接开启旧 submit（扩大既有精确 sudoers grant，拒绝）；保持离线等待方案 A（可回退但不满足 B）。推荐独立 verb 以最少额外持久状态表达授权边界；它不是一次性 sudoers 或真实 AWS 认证。

### 时间与人工交互

- VM 每次 exchange 的 1800 秒独立绝对 monotonic deadline 保持原样；Mac 当前 read/write 各自重开 deadline，D1 blocking readline 和本地 constructedAt 都不能直接用于 live。第二帧人工准备、导入、两次确认、耐久保存、证据审核与写入必须共享一个剩余预算；第三帧 index 读回/ACK 使用独立第三帧预算，不把两帧混成单次 1800 秒，也不将每个动作各给 1800 秒。
- Mac 不可读取 VM 单调时钟。保守以之前回复开始写入前的本地 monotonic 时刻为下一轮上界起点（VM 不会在收到上轮完整回复前开始下一 exchange），因此包含 VM 冻结/持久化准备时间、可能提前拒绝；另结合已声明 UTC window 截止，仅收紧。实际 VM 接收时间/monotonic 仍由 VM owner 判断，不宣称跨机器同步。禁止通过刷新预算或改大 wait 降低超时概率；如果真实 60 GiB 演练无法满足，另行审阅方案，不能上线赌时间。
- D2 必须提供 challenge/目标与截止可见的本地交互，在同一会话等待用户准备/导入固定 0600 三原件（D1 当前立即读文件，无等待准备步骤）；所有等输入使用有限非阻塞 FD/selector 读取、精确有界行/EOF/拒绝检查。禁止后台读取线程、自动调用 AWS 或自动创建快照、无限轮询、独立新预算。磁盘 fsync/系统调用可能阻塞，不能保证强制中断；返回后立即检查同一绝对 deadline，超期绝不发回复/ACK，未知磁盘结果保留。保持不回显原始 AWS 额外数据。
- 分离 Mac 本地 request-observed、reply-constructed、write-complete 和 VM request-sent/reply-received 记录：Mac 结构审核使用本地观测作为保守时序检查，不命名或声称 VM receipt；VM 继续用真实 sent_times、received_at 核对，跨时钟偏差可拒绝、不能绕过。保留 64 KiB reply/32 KiB transfer 及原件大小，旧协议不变。
- 一旦发生拒绝、超时、半帧、错误原件、未确认 fsync、SSH 断开或非零/未知退出：消耗同一会话，停止本地 SSH 子进程，仅观测原任务，绝不 reset/stop/restart 未证实 generation、自动回连/重交或解除冻结。systemd 独立拥有任务；真实 VM 原 stop-post/冻结与证据读取仍是事实来源。

### D2 实施范围及回归门禁（待明确授权）

允许新增受限 VM 精确 verb、manager/原件 mode 绑定及历史/cleanup 兼容、Mac 私有人工 peer 接线和可中断交互/共享 deadline；仅写源码和本地离线 fixtures。必须验证旧 v1 逐字节、旧 grant 不匹配新操作、伪造 mode、manager/argv/InvocationID/cleanup 不匹配、同一 retention 冲突、历史只读 v1/v2、半帧/未知结果、剩余时间不重置、人工准备超时、原件篡改/拒绝、写前再核查及 VM owner 门禁。CI 3.14.10、默认、3.10、Runtime/C1；不实际发 SSH、调用 AWS、执行 systemd、安装 sudoers、部署或生产操作；保留 Mac 公共 submit 禁用。D3 另审受限发布入口、真实 Mac/Darwin 耐久、60 GiB 时间窗、G3 权限及现场准入。

状态：**D1_SOURCE_CI_VERIFIED / D2_DESIGN_LOCAL_REVIEW / MANUAL_LIVE_DISABLED / PRODUCTION_NO-GO**。无源码改动。明确批准上述新 VM 权限合同后方可实施 D2。

## 0B. FI-MAC-1B9D1 — 离线操作员流程（原本地记录，PR #3095 已合并）

[PR #3094](https://github.com/sanqin888/sanqinMVP/pull/3094) HEAD `b991e9d6c5dfffa44cb38b1f456e28dff2503420`、[CI #7893](https://github.com/sanqin888/sanqinMVP/actions/runs/47587819746) SUCCESS，squash 合并 `dev@0edd6cdf862c32a98a8b7cb7d1d36c69faa3892e`。1B9C SOURCE/CI VERIFIED（Linux fixture，不代表 Mac 真机或生产）。

D1 是同一 Mac Runtime/Ops owner 的私有离线 orchestration，非新增公开命令或活动协议。继续使用已审阅的 `Review(manual_protocol=True)` 第二帧，独立提供声明窗口、观察时间和离线 requestSentAt；私有本地绝对 0700 目录中输入固定 `sts.json / instance.json / snapshot.json`（各 0600、单链接、最大 256 KiB）。FD/no-follow/读回身份检查复用 offhost；禁止覆盖、链接和非私有输入，不从 AWS 拉取数据。

`sanq_install_manual_operator.review_and_build` 先检查时间/目标/快照/STS 结构，展示 canonical 见证候选全文、三份原始摘要和明确 off-host/Console/CloudShell/MFA/精确快照/不导出凭据/单窗口声明，必须输入完整 `WITNESS <sha256>` 才继续；只接受精确有换行的有界文本输入。依照既有 create-only 文件/目录 fsync、Darwin F_FULLFSYNC 与 readback 机制原字节复制 `manual-{sts,instance,snapshot,witness}-<installationId>.json`，不重构 AWS JSON。二次提示 `APPROVE <sha256>` 或 `REJECT <sha256>`，再次读回四原件后复用 1B9B 原决定持久化，拒绝不构建回复，异常/EOF/超期消耗本轮，未知文件保留。局部原件写入无回滚；无重交、无覆写。既有 B/C 原件/审批合同不变；D1 同一 Review 的四份保留原件在后续证据及 offhost 审核再次读回。

批准后从原件构建唯一 v2 canonical reply（只投影必需快照字段，不回显附加 AWS 元数据），调用既有 EvidenceReview 绑定同一轮及完整字节；不生成第二个审批，不接旧 peer。返回私有 bytes/claim 和非权威观察，`constructedAt` 仅为本地构建时刻，用于离线模拟 `reply_received_at`；`vmReplyReceivedProven=false`，不能作为真实 VM 接收时间。保留现有 1800 秒/64 KiB/32 KiB。输入流只是离线交互模型，不证明真实 TTY 或真人，阻塞 readline 本身没有实时硬截止，只有返回后截止检查；D2 必须基于真实 VM 单调时钟统一预算、可中断交互、精确写入/接收及故障保持冻结，不能将本地构建时间冒充真实 VM receipt。

新增 `test_sanq_deploy_install_manual_operator.py` 17 个测试方法，含原件、双端验证、无原始额外数据回显、拒绝/EOF/权限/链接/超期/重复/同步失败/原件篡改及旧 live 阻断。仅静态审阅、未运行 CI；不变更 public CLI、peer、LiveChannel、VM 源码、权限或交付清单。D2 激活受控 Live 与 D3 public submit/现场门禁分别需独立明确授权。生产 NO-GO。

## 0A. 1B9C 接线前真实消费者审阅（2026-12-05）

基线 [PR #3093](https://github.com/sanqin888/sanqinMVP/pull/3093) HEAD `16ee91c638a35b92dfbbdcf3e8289441fe8fad14`、[CI #7891](https://github.com/sanqin888/sanqinMVP/actions/runs/47582234171) SUCCESS、squash 合并 `dev@549e7aa95ec30ce60f92a77d912b20d4452e77c3`。Release 3.14.10、默认、3.10、Runtime、C1 3.12.15 均通过；无 Mac 真机耐久或生产验证。1B9B 源码/CI 已验证。

本次继续任务，实查 1B9C 的消费者后发现三个不能隐式跨过的边界：

1. **VM 不是独立离线 validator。** `install_minimal_executor.py:1048–1083` 在原第二帧核验后依次保存 snapshot-review、派生并发送 index、接受 ACK、持久化 offhost、审阅 recovery material；当 `_write_tools` 为真即开始工具写入准备。直接增加接受人工 method 的分支会改变已有 root installation-submit 准入，即使 Mac 公共 submit 保持关闭。不得用旧 method 或布尔 true 伪装来源，也不得仅依赖 public CLI 尚未开放隔离 VM 端。
2. **1B9B 的成功决定目前也终止 Review。** `sanq_install_manual_admission.retain_decision` finally 将 `review.failed=True`（包括 APPROVE）；`EvidenceReview`、`Review.inspect`、offhost 等拒绝该轮继续。不能清除 failed 或另造同一 challenge 的 Review 跳过一次性门禁。需明确同一会话的单向状态转移：批准且耐久核对后才有人工证据审核状态；拒绝、缺失、异常或未知永久终止。先做离线转移回归，不能直接接 live supplier。
3. **身份与原件必须贯通。** 现有第二帧 request 不直接携带 sourceSha/retentionId，VM 可从已校验的 intent（`_installation_record_value`）取得 targetSourceSha/retentionId，历史校验必须使用同一 intent 而非回复自报。第三帧 index 及恢复材料检查需要保持旧 schema 及旧字节语义，新分支绑定 method、witness digest、decision digest 和本轮 identity；当前 1B9B 原件保存摘要而非原始 AWS JSON，摘要不能单独证明批准，Mac 必须重新读回批准原件并核对原始见证及三份 JSON。VM 可保存经审阅的批准原件与必要的绑定投影，但不能声称独立认证 AWS 或 Mac 磁盘。若要求原始 AWS JSON 全部随帧传输，三份单件 256 KiB 的输入上限与当前 64 KiB reply 预算不兼容；不能默默增大预算、截断或重新序列化冒充原始输入。

### 实施选择与门禁

- 推荐 1B9C 先做**默认拒绝 live 的版本化合同扩展**：独立人工分支结构审核、原件校验、单向审批状态、历史与第三帧索引双版本的离线 fixture；保留原 v1 全部输入/输出/历史语义。新协议必须在原活动安装调用点明确阻断，不能由回复自带字段选择开启。只由后续明确授权的受限调用上下文决定是否接入活流程，不增加通用 CLI 开关或从证据自报值启用。具体激活授权、精确 sudoers 与现场演练留 1B9D。
- 替代方案：直接修改当前活动 VM validator 并接到旧 installation-submit；减少接线步骤，但会提前改变 root 准入，拒绝在未明确批准此影响时使用。继续保持旧协议、等待方案 A 则不引入新边界，但阻断人工方案 B。
- 1800 秒仍不变，实际单调时钟仍由 VM live exchange 控制；本机声明时间仅辅助。新旧端不匹配、缺审批原件、REJECT、过期、未知或摘要不一致都拒绝；任何历史读取不得触发真实安装。新分支不进入 17+Manifest、九 helper 以外的新增 VM 依赖；若确需新增交付件另行审阅。

### 1B9C 实施结果（用户已授权，本地待审）

**LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / MANUAL_LIVE_DISABLED / PRODUCTION_NO-GO。** 采用 B 类增量合同扩展：旧认证 v1 永久保留，不设置临时兼容回退/收缩任务；新增独立人证 v2 只供离线验证/历史重算，未切换活流量。回退为不激活新分支，不能覆盖已保存原件或把 v2 改写为 v1。

- 第二帧外层 reply 仍 v1，内部 evidence 新 `schemaVersion=2`，固定 method `operator-cloudshell-manual-witness-v1`、`authenticatedAwsSession=false`，在原共同字段外仅加 `witnessOriginal/witnessDigest/manualAdmissionDecisionOriginal/manualAdmissionDecisionDigest/operatorIamArn`。两个原件分别严格 canonical ASCII JSON（各不超过 16 KiB）；整帧仍 64 KiB。仅传快照必需字段及 region/zone，三份 AWS 原始 JSON 留 Mac，不传额外 AWS 元数据。
- VM 在独立离线上下文取得 source/retention，历史重算从已校验 intent 获取，复核完整见证原件、决定原件、身份、三个 AWS 摘要、snapshot、challenge、窗口及批准决定，重算见证观察和决定结构，不接受仅摘要、REJECT、错源、旧 method 冒用或过期。VM 不具备 AWS 原始 JSON，不能验证其内容/真实性或 Mac 磁盘耐久；结果继续 false 权威。
- Mac `Review(manual_protocol=True)` 明确离线模式，`manual_attempted` 一次性；仅 durable APPROVE 后保存原始字节关联，默认旧模式仍终止，REJECT/异常/未知/二次尝试终止。证据审核重新读回批准文件、核对三份原始 AWS 字节及见证、快照投影、当前本机时间和声明时间；不接受外部 permit，不清除 failed、不重建轮次继续。
- 第三帧外层 transfer/ACK 仍 v1，index 新 v2 增加 `verificationMethod/witnessDigest/manualAdmissionDecisionDigest/operatorIamArn`，同时 Mac 核对第二帧 request/reply/evidence 精确摘要和快照身份/时间；在同一目录再次读回批准原件才允许离线 index 持久化和模拟 ACK，ACK 继续绑定 index 全字节。历史 VM index/receipt 从原件重新派生；旧 index 保留原 v1 字节语义。旧 VM 离机 receiver 不接受 v2，恢复材料独立 index 比对仅为关联，不是批准证明。
- VM 活调用点在 validator/持久化之前拒绝人工 method/v2，validator 默认也拒绝人工模式；Mac `open_live` / `LiveChannel` 构造及写入拒绝人工模式，未改 peer/public CLI。未加入任何 live 激活开关。原 1800 秒、64 KiB、32 KiB、17+Manifest、九 helper、双锁和所有 AWS/生产权限不变。
- 新 `test_sanq_deploy_install_manual_protocol.py` 共 18 个测试方法，覆盖双端/第三帧、审批/过期/缺原件/篡改/重放、旧新版本不匹配、长度预算、VM 活调用点与 Mac 禁启动、真实历史 fixture 的 v1/v2 重算。仅静态审阅，MCP 无测试执行权限；后续 GitHub Actions 为权威。Mac 真机、原始证据保留目录的跨克隆防护、60 GiB 快照 1800 秒时序、实际人工操作与 Live 激活仍待独立验证/授权。

## 0. 1B9B 实施续记（2026-12-05，PR #3093 已合并；以下为原本地记录）

用户明确批准仅离线决定持久化，保留 1800 秒。新增 `sanq_install_manual_admission.py` 与 `test_sanq_deploy_install_manual_admission.py`；显式决定及确认的原始见证摘要须与本轮完整结构复核匹配。按 installationId 固定文件名，在操作者确认的同一私有目录中一次性创建，拒绝覆盖；记录原始证据摘要、目标、窗口、决定时刻及截止，文件与目录同步、Darwin fullsync 和读回后仅返回观察。所有尝试终止内存轮次；晚于截止完成同步亦不返回成功，不删除未知文件。不是签名或真实用户身份验证，原始 AWS JSON 与见证需另存；本机时钟不可信，目录替换/删除/旧盘恢复不在防重保证内。未运行 CI 或 Mac 真机测试；没有 live/SSH、VM 合同变化或生产授权。1B9C 仍需独立审批。

## 1. 最新基线、事实与所有者

- [PR #3092](https://github.com/sanqin888/sanqinMVP/pull/3092) HEAD `70237f2265e5bcb9ba61cf882b36f7a2e1701470` 经 [CI #7889](https://github.com/sanqin888/sanqinMVP/actions/runs/47576509239) SUCCESS，squash 合并 `dev@9d9d8b4587d0a5b913ce86ab8a5bd4c65df451ce`。Release Python 3.14.10、默认、3.10、Runtime/C1、相关汇总检查通过；不是 AWS/VM 真机安装验收。
- `ops/release/sanq_install_manual_witness.py::ManualWitnessReview.inspect` 当前是**纯内存、零权限的结构审核器**：绑定原 `frames.Review` 第二帧、`sanq-operator` IAM ARN、人眼声明、三份未签名 AWS JSON 与最长 1 小时的声明窗口。即使匹配，`manualAttestationAuthorizedForProduction=false`，`awsOriginAuthenticated=false`、`canExecute=false`。
- Mac 私有 `sanq_install_peer.observe_one_session` 在获得真实 `LiveChannel` 后，能够实际向 SSH 写入三帧回复；接入后 **不是演练，也非只读**。当前公开 `sanq-install.sh` / `sanq_install.py` 仅包含 `status/check-target/evidence`。
- VM 原唯一安装事实 owner `ops/release/install_minimal_executor.py` 的 `_installation_snapshot_content_value` 在 4952–4958 行严格接受 `operatorVerification` 八字段，其中 `method=operator-authenticated-aws-session`、`authenticatedAwsSession=true`；Mac `sanq_install_evidence.EvidenceReview` 同样强制旧合同。**不能把方案 B 的人工声明伪装成旧程序认证**。
- 原 VM 的 `SNAPSHOT_CONTENT_VALIDATED` 结果虽然标明内容核对成功，仍明确 `awsOriginAuthenticated=false`、`trustedTimeProven=false`、`restoreProven=false`、`snapshotAvailable=false`、`canExecute=false`。不能从通过该结构校验推导快照可恢复或安装成功。

## 2. 两条具体架构变更边界与替代方案（正式修改前另行授权）

### A. VM / Mac 快照证据合同

| 选择 | 实现与原合同影响 | 风险及结论 |
| --- | --- | --- |
| **推荐：显式新版本人工见证分支（扩展—收缩，仅增量）** | 在原 VM `_installation_snapshot_content_value` 和 Mac `EvidenceReview` 的协议所有者中共同支持新的 `operatorVerification.method=operator-cloudshell-manual-witness-v1`，用明确人工 `witnessDigest`、`manualAdmissionDecisionDigest`、`operatorIamArn`、本轮 challenge/快照/维护窗口、来源声明与新旧语义分开；旧 `operator-authenticated-aws-session` 原义保留不变。人工分支绝不声称 `authenticatedAwsSession=true`。 | **修改 VM ↔ Mac 外部合同、快照证据原件与历史验证逻辑**。必须新增版本化双端 fixture、canonical 序列化及长度预算、老旧端拒绝、新旧/跨方法不可互换/重放测试；明确另批授权后才能修改或启用。 |
| 保持 VM 旧 schema，人工包填写 `authenticatedAwsSession=true` | 无源码变更，但把人眼确认偷换成程序来源认证 | **拒绝**。会破坏可审计真实性，且和 FI-MAC-1B8 常 false 的来源事实冲突。 |
| 继续阻断实时安装，等待将来方案 A | 保留所有现有 VM 合同 | 技术风险最低，但不满足用户目前选择的方案 B 首次安装推进目标；仅作为无法批准新安全合同情况下的回退。 |

**拟新增人工分支的“通过”语义只是人工材料准入核对 PASS**，不得自动变成 `awsOriginAuthenticated/snapshotAvailable/canExecute/recoveryReady/restoreProven=true`。审阅与耐久后的人工批准是允许提交快照证据的单个前置条件，VM 安装源/恢复/冻结和生产写入仍由原 VM owner 决定。方案分支只允许受审的完整原始包，不接受独立布尔开关、仅根据哈希声称批准或外部“现成 permit”。

### B. 一次性人工批准记录与可靠离机索引

- 目前 `ManualWitnessReview` 仅在一次内存对象上拒绝重复，**没有** durable approval、重启后不可重用证明、已签署操作者批准记录或经 Mac 所有者确认的离机耐久副本；它不能变成第二个安装成功权威。
- 拟将 `manualAdmissionDecision` 定义为**显式用户本机人工动作**，同一事务固定 `sourceSha/retentionId/installationId/challenge/snapshotArn/目标实例/原始三份证据 SHA/见证包 SHA/审核窗口`，明确批准或拒绝、输入时间和仅本次窗口有效。只应在审阅后的 Mac 私有 owner 中用 `O_CREAT|O_EXCL|O_NOFOLLOW`、0600、文件与目录 fsync、Darwin F_FULLFSYNC、原字节读回做 create-only 记录；错误/断电/已存在/不明确时永不覆盖、不猜成功、不再提交。
- 应与现有 `sanq_install_offhost.retain_index` **职责区分**：批准记录只说明某真人做过决定，不是 VM 的 `snapshot-index-ack`，不能代替第三帧现有离机索引存储和 VM root 原件。无授权不可扩展 `offhost` 担任人工审批第二权威。
- 要确定一次性决定绑定的是**原始见证输出**而非重构 JSON、确定人工动作与 SSH 写入顺序，且人工拒绝/关闭窗口后不会继续先前 live SSH。任何故障保持 VM 事故冻结与 Mac UNKNOWN/NO-RETRY。

## 3. 时间窗口实际冲突，不能静默扩大

`frames.Review._snapshot_request`、VM 现有 `maxWaitSeconds` 和 `sanq_install_live.LiveChannel` 的请求/回复上限是 **1800 秒（30 分钟）**，而 FI-MAC-1B8 的人工批准**声明窗口**最长 **1 小时**。后者**不延长** SSH/VM 30 分钟实际等待，更不能证明 AWS 60 GiB 手动快照在 30 分钟内从创建到 `available`。

目前真实人工方案在第二帧取得随机 challenge 后，还需另一个获授权身份**创建**快照、等待 `available`、用 `sanq-operator` 查 STS/实例/快照、人工核对和录入批准。全部需在真实 VM 等待内完成；其时长并未经过 AWS/VM 演练证明。**提前创建旧快照**不满足本轮 challenge，也不能缩短合法流程。

后续必须先在可回退、非生产环境做只读计时与受控人工演练，选一个明确方案：
1. **保留 1800 秒，只允许现场经核准且全链实际可完成的窗口**；超时就冻结、现场审查恢复，不重试。最少改动，但一旦等待超时可能形成长期维护冻结；
2. **正式另行审阅延时/拆分冻结-取证-恢复阶段**。会改变 VM 协议、持久标记、原双锁、隔离/停写及等待期间业务可用性，需要用户单独批准；不允许仅调大 `maxWaitSeconds` 或回连重交来绕开根因；
3. 等未来方案 A 的程序来源审核或独立已审 AWS 协调器（用户当前选择延后），不暗中引入。

**本阶段不调任何超时、不接入 SSH。**

## 4. 现场 IAM、快照和系统权限三道分离门

- `sanq-operator` 已用 MFA/STS/Lightsail 只读实例与历史手动快照完成操作者回执，`GetInstanceSnapshot` 可调用；**没有本批批准创建快照的权限**。若需新建准确 `sanq-runtime-<challenge>`，应为另一受限快照创建身份/维护窗口独立审批，不默认用 AWS Root 操作，不把任何凭据存入 Mac/VM/PR。
- 生产 VM `ubuntu` 的密码 sudo/cloud-init 方案 B 仍是 **G3 PRODUCTION NO-GO**，`sanq_install_sudoers.py` 只是对固定 source/retention/purpose 的准确临时授权**候选**。sudoers 本身不保证只执行一次且必须按授权窗口撤销；旧 VM 及 Mac 活管道不能以“临时规则已生成”为依据直接执行。
- 真实 Runtime 首次安装还必须证明可用的受信 bootstrap/Manifest、原九 helper 与 Docker/systemd 服务门禁、原双锁/停写、离机回退包及活快照、Mac 完整源文件权限、真实 root 历史只读原件与全业务验收。FI-MAC 1B9 的协议工作不能替代它们。

## 5. 建议拆分批次、回归和验收

1. **FI-MAC-1B9A：只读协议决议（本批）**。确认新 `operator-cloudshell-manual-witness-v1` 是否被正式批准为 **VM/Mac 双端增量替代分支**、人工决定原件保存 owner 与时序、1800 秒策略；本批只写规范，不修改代码。
2. **FI-MAC-1B9B：独立离线人工决定存储与 fail-closed 测试**（需新的明确授权）。无 live/SSH，针对同一源/目标/维护窗口保存 create-only 0600、fsync/readback、故障/重复/覆盖拒绝，返回受限**观察结果**，不发 VM ACK 或批准真实安装。
3. **FI-MAC-1B9C：VM / Mac 人工来源协议新分支**（必须明确授权影响 VM 原 owner/外部合同）。原值语义不变，精确同时更新 VM validator、Mac evidence validator、原 canonical 持久审计与第三帧离机索引，补足新旧组合/版本/未升级消费者/错来源/重放/超时双端回归；CI 检查覆盖 Python 3.14.10、默认、3.10 及 Runtime/C1。
4. **FI-MAC-1B9D：最终公开 CLI `submit` 和真实安装**（明确的后续独立源/生产授权，不在上述代码批次内）。受审单窗口/精确 sudoers/源和恢复验证后人工许可；不中断事故冻结、不自动再次触发。

**回归必须覆盖**：冒用旧快照和自动快照、Root/错账号/错 Region、人工包参数/时间/摘要污染、审批缺失/拒绝/过期、Mac 无法 durable 保存、VM 标记已存在、双端协议版本不匹配、SSH 断开/半帧、快照超过 1800 秒、已写回复但未收到退出码、成功返回≠安装完成、人工拒绝后的不可重交、准确 source/retention sudoers 撤销。所有缺证返回 BLOCKED/UNKNOWN，不以传输/内容哈希充当“来源已认证”。

## 6. 本地审计结论

**当前：** 新离线人工声明审核器已随 PR #3092 合并 dev；正式 VM/Mac 人工准入协议未修改；没有源头自动 AWS 验证、真实签署审批原件、快照创建许可、可用真实安装计划/业务依赖或生产 sudo/首装授权。生产保持 **NO-GO**。下一步应先请用户选择上述协议扩展和时间窗口策略，完成边界授权后才能写 B/C 批代码。实验 `SanQ-G3-LAB-20261205` 与两份 G3 手动快照继续待独立清理授权，生产旧快照不在清理范围。
