# Runtime R4-P4-C 最终入口与现场验收合同

## 2027-01-02 UTC — R4-P7-C 单轮源码候选实施（本地待审，CI PENDING，现场 NO-GO）

用户已明确授权限定三项受信源码的源码实现及配套回归、现场辅助工具，尚未授权此次远端提交、双端归档/激活或真正现场操作。基线 `dev@0e198ebbfaed109999e406ff7378896583a05713`（P7-B PR #3155 / CI #8044 已全绿）。固定候选 round：`17e2e1fd2060d52676695f94`；不复用 P6-D 或其他历史轮次。以下旧方案小节保留为设计历史，若有“待源码授权/未生成 round”以本节为准。

- 受信 22 项仅改变 `sanq_outer_live_mutations.py`、`sanq_outer_session_cli.py`、`sanq_outer_bound_entry.py`。候选源码硬开关为 True，但必须是 exact Scope + 固定 round；其他轮次、无 Scope、主开关 False 均拒绝。实际 VM/Mac phase、绑定入口、逐动作 writer 均独立 gate；双方 hello 和 preflight 报告有效 gate。签名、时限、原双锁、Protection、rclone 严格指纹及原动作白名单保持不变。VM 持锁检测 durable admission/round/preview，拒绝跨 nonce 消费；exit 必须绑定原 isolate admission，已有任何额外同轮 admission 即拒绝。不能把源码 gate 当成操作授权。
- 外置 `sanq_outer_p7_field_prepare.py` 使用精确固定 launcher、独立审阅的 candidate Git commit/manifest、旧 P6-D archive、旧 P6 helper SHA；只接受正好三项差异。禁止自动创建快照、运行 Protection、操作 Timer 或审批。提供 270min 计划/budget、precheck/arm/materialize、五个固定 Mac phase、create-only attempt/result、VM incident 只读观察和受限 recover-original；若没有任何 root admission/round/preview、原外围及 paused Timer 被真实重核，允许无签名或仅完整验证 VM witness bundle 的事故分类进入单独人工确认的观察路径。复核 incident SHA、创建事故 attempt 标记后才提示另一个 VM terminal 一次性人工 start；其他/未完成/已消费 exit 均不可自动恢复、不可重放动作、不承诺 signed exit 或最终业务 PASS。实际未知状态可能直接拒绝输出结果；保留原件。需要现场另行核准具体工具字节、证据、独立授权与窗口。
- 补充 `test_sanq_outer_p7_field_admission.py`（12 个隔离测试方法；gate/错轮、wire 绑定、入口拒绝、跨 nonce 消费、预算、工具回执与事故分类），适配既有关闭态回归；保持真实 signed SSH lab 的独立 synthetic Scope 有效 gate 为 False（无 Scope 也拒绝），现有 lab 用例不删。新增测试同时进入固定 CPython 3.14.10 CI lane 和通用 release discovery。当前仅静态审阅，CI 尚未运行；尚未证明实际完整 _serve_mac/_serve_vm 正向写入及事故恢复端到端，不人为制造生产故障。
- 原 19 项受信源码、固定 launcher/交付成员、正式 installer、sudoers、生产 Timer、实际入口/历史档、严格 rclone、DB/应用/依赖保持不变。候选未安装，**实际生产入口 LIVE_MUTATION_ENABLED 仍 False**；canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO；不晋级 main、发布 image 或部署。待用户授权提交 PR→dev、两套实际 CI 全绿后才编制 exact Git 22-source manifest 和双端切换材料；切换、写入现场和关闭候选另行独立授权。

## 2027-01-02 UTC — R4-P7-C 正式外围隔离与独立安全退出准入方案（本地待审，待源码授权）

前置 P7-B [PR #3155](https://github.com/sanqin888/sanqinMVP/pull/3155) final head `1181fb721c3b7c3b45913bad7f1faba5111fa3dd` / [CI #8044](https://github.com/sanqin888/sanqinMVP/actions/runs/53250687683) 实际 SUCCESS（10/10 jobs；3.14.10 lane 新增 12/12、system Python 与 3.10 release discovery 各 2185/2185），已 squash 合并 `dev@0e198ebbfaed109999e406ff7378896583a05713`。下方 P7-B 的本地待审/CI PENDING 为历史。正向现场仍仅 P6-D read-only/preflight 与独立恢复 CLOSED；P7-B 是 fixture CI，非正式退出现场证据。

### 1. 现有门禁与授权边界

| 实际源码 | 静态结论 |
| --- | --- |
| `sanq_outer_launch.py` | 固定独立 launcher 的 config 源清单恰为 22 项；Scope SHA、两个 candidate SHA、目标、双签名 trust pin 与 sourceCommit 绑定；VM 只读入 root 私有目录的核验字节。不改变 launcher、config schema、固定 SSH/sudo 命令或安装合同。 |
| `sanq_outer_session_cli.py` `run/_vm_hello/_mac_hello` | 双端 witness/isolate/exit 要 gate=true，preflight/review 本身只读；握手检查同一 gate，review 仍须原始签名 bundle/admission。 |
| `sanq_outer_bound_entry.py` `open_bound_session/prepare_mac_peer` | gate=true 之外须 pinned verifier/transport/history、原双锁、Protection、fresh Foundation、log anchor、独立 grant 与 create-only admission；exit 必须绑定历史 isolate approval，并禁止消费既有 action root。 |
| `sanq_outer_live_mutations.py` `_gate/_run/_intent` | gate=true 之外，逐动作检查真实 WorkerDrain/TaggedProbes/Foundation、grant 有效性、admission、双锁、root、Protection/pins、可信路径、命令及持久意图白名单。 |
| `sanq_outer_field_prepare.py` / signed transport lab / tests | P6 helper 明确要求 gate=false、旧 source/manifest、空 signed receipts；lab 和多项回归明确断言 gate=false。直接全局翻转一个常量会改变所有合法新 Scope 的准入，且与原 helper/test 合同冲突；不得删断言、放宽门禁或借临时补丁执行。 |

建议不是裸改 True，更不是通过 env/CLI/monkeypatch/忽略 CI 来绕过。**待独立授权的最小方案**：仍保留全局硬 gate，在一份可审计、仅用于首轮现场的受信源码候选中，明确启用 gate 并增加固定单轮限制（新随机 round ID 在编制候选前分配，尚未生成；不把动态 Protection/Scope 摘要预写死）。所有三层既有 gate 同时要求该唯一 round，适用 witness/isolate/exit；review/read-only 行为保持原约束，exit 在历史保护窗口结束后仍可通过原独立审批救济，但不得再 isolate。新 round 不是签名授权；必须继续满足原全部签名、时限、历史、锁、Protection、逐动作和一次性回执 Guard。候选只允许 Nginx 原合同/Clover 精确 stop/start/退出，不允许 install/Runtime START/迁移。不能仅在外置 helper 限制 round；根写入层必须独立拒绝错轮。候选如要改变 gate 必须通过正式受权的源码 PR 与全 CI，之后才可现场安装该独立入口；关闭候选须同样经过精确来源/独立核验，不能手改现场字节。建议实际修改范围仅 `sanq_outer_live_mutations.py`、`sanq_outer_session_cli.py`、`sanq_outer_bound_entry.py`（22 项中最多这三项；具体差异待授权），相关测试及外置 prepare/audit 工具独立审阅；其余 19 项、固定 launcher、installer、sudoers、交付清单及应用 image 不动。正常关闭态和错轮/旧轮拒绝必须继续有实际回归；开启候选的测试只在隔离目录与受控适配器中验证，不执行生产指令。备选：保持当前 False，只做隔离验证（无法完成生产正式隔离/复业）；不推荐无 round 限制的全局 True 或新通用 root 入口。此为设计提案，不是已经实现/授权的 gate。

CI 的额外约束：`runtime-r4-p6b-signed-ssh-lab.yml` 对 session CLI 改动触发（真实 stock hosted Jammy loopback lab），不能只检查普通 ci。该 lab 入口与 forced peer 均显式要求 False；开启候选须先审阅其 synthetic 轮次如何保持有效门禁关闭，并证明不可能进入现场 writer，仍跑原 14 项和新增错轮拒绝，不可直接删除 False 检查、让 lab 在可写 Scope 下运行、跳过 workflow 或仅测试旧 transport。既有回归中的关闭态断言同样须有等价且不减弱的隔离验证；若无法在保持现有 hard gate 和原 lab 安全约束时通过全部 CI，停在 NO-GO 并另审方案。此处尚未决定具体测试实现。

真正准入前还需解决两个观察缺口：P7-B 真实 helper 组合尚非 `_serve_vm/_serve_mac` 全链；P6-C 真 SSH lab 是 synthetic body。候选 CI 应覆盖实际入口 gate 一致、错轮/旧轮、错 scope/config、原锁/证据/签名、完整隔离/退出合成 Host 的组合、动作消费/中断和完成回执；尤其在 MAC timer-authorized 后 CLI 输出人工提示前的外部 race 不可声称硬性排除（信任操作员，不提前执行）。不用生产制造故障；真实现场只做一次正向，事故按实际观察另审。不改变 30min/24min/20min/300s 等硬限。

### 2. 候选与提前布置

1. 源码授权前先完成此设计审阅；候选通过实际 CI 后，由准确合并 commit 的 Git 对象离线提取逐文件 SHA256/manifest，不以随意 checkout 或运行期变量代替。entry sourceCommit 与原安装 sourceSha/Retention/Kit 是不同身份；不得修改原安装 source f8d971c5 或冒称更新了 runtime。
2. 新外置 helper 必须明确区分关闭态、启用候选、首次 preflight、witness/isolate/review/exit 和独立事故观察；不替 signer 自动批准、自动重试、调用任意 shell 或自动 start Timer。新工具须预审/绑 exact SHA、保留 closed rounds、检测双端原件/历史归档；不得复制 P6 helper 的 recover 到已有签名收据的现场。先准备候选但不激活，旧 P6-D 私有根、round/receipts/config、P6-A 与更早 reference 原样保留，另获归档/激活授权；原固定 launcher/trust/key/pin 校验不变。双端签名角色及 SSH agent 有效期必须覆盖计划，必要时在各实际阶段前独立确认身份/口令，不在日志持久化秘密。
3. 现场窗口前重新确认原外围、真实三 Timer 完整时钟、无 jobs/服务运行、严格 rclone 指纹、当前固定候选 api/web bytes 及 Nginx original/maintenance effective digest；旧 P6-D digest 仅作参考，不把变化的新文件冒认旧值。先审阅候选和安装状态，再使用新 round fresh 手工 AWS snapshot（root）/独立 sanq-operator witness、fresh prewindow（不超过 900s；witness 顺序按 builder）及一次原 R3 Protection，DB 额外完整回读继续 DEFERRED。每次独立核准证据原件与新 SHA，禁止沿用旧 Shell digest。
4. 新 Protection 完成后 create-only 双端 Scope/Config、候选文件、同一 config/source/manifest/SHA、两个 trust pin；真实 preflight 须完整 signed finish/SSH exit 0，结果 gate 状态应等于已授权候选，canExecute=false。若候选或预算不符，不进入 witness。审批每阶段独立；现场授权不由 CI 或源码授权替代。

### 3. 现场窗口及实际执行顺序（规划，非执行命令）

保守预算 35min Protection + 10min 双端制备 + 5×30min 会话上限（preflight、witness、isolate、review、exit）+ 5×1min 交接 + 60min 独立事故预留 = 260min。建议为新轮至少预留 270min（额外 10min 操作余量），结束距首个实际自然 Timer 触发严格大于 120s；另核最大 Scope 8h，Scope end=protectionStop、总窗口末 60min 独立应急。所有可提前动作在窗口外准备，进窗口前须实际观测三服务 idle/success、无 jobs；基准 UTC 07:30/08:30/09:30 不是实时钟保证，必要时等三者完成后选择新窗口。不得修改 Timer、设临时 stamp 或拖长原 deadline 换时间。

关键子预算：Mac intent 首次签发即开始最多 30min grant 生命周期，VM witness 和 isolate approval 的期限取最早者；isolate 的 wire/alarm 在两端绑定必须至少剩余 1440s，故 intent → isolate 双端 bind 实际少于 6min；建议操作目标 4min 内完成交接/审批（预留 ~2min，仍以实际 deadline/报警器为准，不是新的代码门槛）。若不能满足，不进入 isolate，也不重发 intent。独立 review 用历史有效时点，不复用 isolate grant；exit 签批新 nonce、绑定 fresh review，wire/alarm 至少余 1200s，Timer catch-up 最多 300s，之后必须有 fresh Origin/Public business probes 和最终收据/SSH EOF/exit0 的余量。保护期满不等于可以继续正常现场，不自动延时；原 exit 历史授权语义保留但超计划仅事故事项独立授权。

| 一次性步骤 | 正向证据与停止条件 |
| --- | --- |
| preflight | source/config/Scope/Protection/原锁/原外围/log anchor；真实结果与配置 gate 一致，exit0；任何失败保持原件。 |
| witness | 交互确认 WITNESS 新 round；Mac consumed intent、VM witness/evidence 双端原件、签名与 SHA、WITNESS_RETAINED、exit0；时间不足禁止 isolate。 |
| isolate | 独立 ISOLATE nonce 审批、同一原件和有效期、持久 admission；候选预览/独立链接切换/语法/reload/worker drain/Clover stop、16 项 Origin + 16 项 Public 矩阵与日志绑定，PERIMETER_ISOLATED、exit0；不开始安装。 |
| review | 新 SSH 只读核历史 admission、原件/实际状态，双端持久 signed review；正向必须 ISOLATED，异常其他分类只按下一节处理；UNKNOWN 拒绝。 |
| exit | 新 nonce 及准确 review 的 EXIT 独立确认；恢复原链接/full Nginx digest/worker drain、Clover 新代际、perimeter-restored 持久回执（此刻未证明复业）；另签 paused clock/restore request，VM 持久 ACK 后仅一次人工 start 三 Timer，观察 300s 内稳定 idle/paired catch-up、双端 catch-up 原件及最终摘要 ACK；fresh 原 Origin/Public 矩阵与日志对齐、业务回执 PERIMETER_BUSINESS_CHECKS_PASSED、signed session-finish 和实际 SSH exit0。仅外围复业验收，canExecute=false、restoreProven=false，既有候选文件与轮次证据保留，不自动清除。 |

### 4. 失败恢复矩阵（授权前必须有可审阅事故方案）

| 已实际观测的边界 | 准入/处置 |
| --- | --- |
| Protection 前，或原 R3/材料/preflight 失败且无任何签名写阶段证据 | 原文件/标记保留。只在独立复核原外围与三 Timer 实际状态、原双锁、严格 Protection 及真正无 signed receipts 后，经额外授权使用符合新候选的独立 observer；不能直接信任旧 gate=false 工具、猜测已暂停/已恢复。 |
| witness 已消费、无 isolate admission | 保留 signed bundle/不补签不重发；须另审只读证明无写入、真实原外围及 Timer 状态。原 P6 recover 的 receipts_empty 会拒绝；**当前缺少这一分支的已验证现场事故入口，必须在候选计划中解决，未通过则 NO-GO**。 |
| admission 已创建、原 round journal 缺失或不完整 | 原 `historical_exit_review` 需要 journal 和原持久 admission；缺失/未知不得伪造或补回执。隔离现场、保存现状、独立事故审查。不能自动进入标准 exit。 |
| 原 journal 存在、独立 review 为 NO_MUTATION / INTENT_ONLY / LINK_PARTIAL / ISOLATED_UNVERIFIED / ISOLATED | 非正向分类不可报隔离成功；只有实际 fresh review 种类/原件完整、合格的新 exit approval、无已消费 exit 时才可走原独立安全退出；不重放 isolate。 |
| UNKNOWN、外部漂移、候选/关键命令 ack 不明、原锁不能取得、existing exit root | 停止全部写入；保留原件/真实状态，不重放，不自动 reload/start/恢复快照，不清 receipt。独立事故方案须按实际分类和用户授权；若旧机仍可能写入，不切另一个实例。 |
| exit 写入后断线、Timer 未授权/已授权但未确认、或 catch-up/最终 ACK/business/SSH 未完成 | 不重复 exit，不凭 MAC 单侧返回或 VM 单侧记录判断 PASS；独立复核实际 timer/service clock、原外围/Clover/log/双端原件，最多在可证明未执行且另获准确授权的事故方案下恢复；若发生 UNKNOWN，先保留、停手，不自动 start/reload。明确已执行 Timer 不重复 start；业务验证未完成不宣布复业。 |

P7-C 审查结论：源代码不存在自动恢复全部 UNKNOWN 的保证；60min 只是观察/事故评估预留，不承诺自动恢复。真正写入候选前应先交付隔离异常回归并审阅上述事故路径的独立只读核验/人工授权手册（特别是已消费 witness 但无 admission、及已消费 exit 后的现场恢复）；不能假装 P6 recover 可覆盖。正常完成后双端保存全部原件、精确证据 digest、时间窗和实际退出码，现场只读核原锁/外围/Timer 与日志；现场退出结果不等于快照恢复证明或正式安装许可。原件留存后另行授权归档启用候选、恢复经核验的关闭态入口或等效经 CI 审阅的关闭候选，确认旧 round 永久 CLOSED。禁止删档或回退到旧已消费轮次。

### 5. 本批状态与下一授权

本批仅静态审查及五份文档记录，未实施上述方案、未生成 round 或候选、没有新现场窗口、未执行测试/lint/build、未提交推送。下一决策：是否授权三项限定受信源码中的最小单轮 gate/一致性修改及配套隔离回归和外置工具/事故方案（先本地审阅，CI 后才可讨论材料激活和现场单独授权）。正式安装器、固定 launcher/交付成员、sudoers、原 rclone 严格指纹、其余源、依赖/DB、历史原件不改，生产 live gate 仍 False，G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO；不晋级 main、不发布 Image、不部署。

## 2027-01-02 UTC — R4-P7-B 签名 Timer 恢复交接组合回归（本地待审，CI PENDING）

P7-A 已经 PR #3154 / CI #8042（最终 head `42ac1dd6590cd7d2fcbf4f4c9336548e09680522`）全绿并合并；本批基线 `9bb22989bcd6e52a7841e7edbf9443fad21cd8d1`。P7-B 是本地待审的隔离回归增量，尚无本批 CI PASS，不代表正式出口或生产准入。

新增 `ops/release/tests/test_sanq_outer_signed_timer_handoff.py`，用临时 Ed25519 密钥、真实 OpenSSH 签名/验签、双向匿名 pipe 上的真实 Wire/PipeFrames、实际 signed round 绑定、MAC/VM Timer helper 和 Journal 持久原件，连接 Timer 请求、签名批准、VM 持久确认、人工启动提示、恢复观察、MAC 最终签名帧确认。使用隔离临时目录、模拟 TTY 人工操作及虚拟 observer 时钟；不运行 systemctl、不连接生产 SSH、不使用生产签名私钥。正向验证双端原始批准/签名、恢复观察原件和最终摘要绑定，`canExecute=False`、`restoreProven=False`，并验证虚拟时钟中的稳定空闲观察。

| 回归 | 隔离预期 |
| --- | --- |
| 三个 Timer 无新触发 | 双端签名交接成功，真实摘要绑定 |
| 配对 catch-up（含排队、未完整服务时钟） | 等待完成后观察、稳定空闲才确认 |
| 错误批准内容 / 错误批准签名身份 | VM 不给持久成功确认 |
| 批准前提前人工启动 / paused clock 漂移 | 拒绝持久确认 |
| 错误 VM 持久 ACK | MAC 不提示人工启动 |
| 错误观察内容 | MAC 不保留成功观察、不发送成功 ACK |
| 错误最终 ACK | 双端已有原件保持，VM 拒绝完成，MAC 单侧返回不代表整体通过 |
| VM 持久确认后断连 / 无启动超时 | 保留批准，不宣告成功 |
| 人工启动后原锁漂移 | 拒绝成功 |

共 12 项；在现有 system Python、3.10 全量 discovery 覆盖之外，CI 增加现有 CPython 3.14.10 离线 lane 的显式测试调用。仅做静态源码与语法核对，未在 MCP 工作区执行测试、lint、build，结果由本批 GitHub Actions 决定。

边界：这里不是完整 `_serve_mac/_serve_vm` 正式退出链、实际 VM root 信任验证、真实 Mac/VM SSH、systemd 或生产外围现场恢复；虚拟时钟不等于真实墙钟测量。提前启动回归覆盖批准被接受前的变化，不证明 VM ACK 发送至 MAC 提示之间任意外部人工竞态都可排除。不得把这些 fixture 或历史 P6-D 证据升级为正式 witness/isolate/exit 现场 PASS。

22 项受信源码、原固定启动器/交付成员、安装器、sudoers、严格 rclone 指纹和既有生产镜像均未改变；`LIVE_MUTATION_ENABLED=False`，生产 NO-GO，G5 NOT RUN，Google Drive DB 额外完整回读及 D4 继续 DEFERRED。不晋级 main、不发布 image、不发起现场动作。

本批必须先经用户审阅、PR 全部 CI 通过并合并，之后复审正式门禁变更、完整退出异常边界与真实现场材料/验收计划；任何新增受信源码修改和生产操作均另行授权，不能因本批 CI 通过自动启用生产写入。

## 2027-01-02 UTC — R4-P7-A 正式外围隔离/独立退出准入审计（本地待审，生产门禁关闭）

[PR #3153](https://github.com/sanqin888/sanqinMVP/pull/3153) final head `434d14b95801f04350cf5101584e2bc19cfba257`，[CI #8040](https://github.com/sanqin888/sanqinMVP/actions/runs/53245876291) 实际 SUCCESS（文档范围 1 成功 / 9 按范围跳过），squash dev `ef893685be1e096afddbf3f1ef229454c6652cbb`。下方本地待审/未提交是历史；R4-P6-D FIELD_VERIFIED / CLOSED，非完整隔离/退出 FIELD_VERIFIED。根据现有合同开启 R4-P7-A readiness audit，不代表已授权 live gate 变化。

### 准入链静态核对及缺口

| 检查点 | 审阅结论 |
| --- | --- |
| `sanq_outer_session_cli.run` / `_vm_hello` / `_mac_hello` | 两端固定 source/config/scope、signed readiness/session request、preflight/review hello ACK 和正常最终 finish/SSH EOF；witness/isolate/exit 双端 gate 拒绝。review 虽允许 gate=false，仍必须有原 bundle/隔离 approval 与真实已持久化 admission，不能拿已结束 P6-D 作为其输入。 |
| `sanq_outer_bound_entry.open_bound_session` / `prepare_mac_peer` / writer `_gate` | 三层仍要求 `LIVE_MUTATION_ENABLED is True`，与入口双端 gate 一致；不能通过命令行开关、内存改值、临时脚本或改信任材料绕过。即使未来另获批准，gate 本身也不是动作授权，原双锁/真实 Foundation/签名/一次性 durable admission/guard 不变。 |
| P6-D 外置 helper | `Trusted.check` 强制 gate=False，固定源/manifest/launcher、历史材料、预算仅覆盖一次只读 preflight，recover 只适用于原外围未变且没有 signed receipt 的轮次。不能直接作为写入/独立 exit 的准备或失败恢复工具；未来新候选须单独审查其 source/manifest、真实候选和窗口合同。 |
| witness/isolate/review/exit | Witness 消耗 Mac intent，VM 原双锁见证并双端保存；isolate 使用同 nonce 和独立审批，完整 Nginx private preview/role link/worker drain/Clover stop/Origin+Public 矩阵；review 只读核历史 admission 并独立实际观察，UNKNOWN 不获 exit；exit 新 nonce 与 review 摘要绑定，逐步恢复、Clover 代际、持久恢复回执、另签 Timer 授权，最后 fresh business GET/端及签名 result/finish/SSH exit0。所有未知/部分写永久保留原件，无自动重试、自动 start、清理或盲目补偿。 |
| 已有验证 | P6-C 真实非生产 SSH/Ed25519 lab 14/14（合成 body），P6-D 真实 Mac/VM preflight 12.525s + 独立 Timer observer，原 `CombinedPerimeterTests.test_isolate_exit_and_fresh_public_exchange` 使用实际核心 journal / Clover / WorkerDrain / pipe，但 Host/进程/HTTP 为 fixture，未组合真实 `_serve_vm/_serve_mac` 与实际写阶段。均复用，不重复已完成单项。 |
| 仍缺 | 正式签名 Timer `_vm_timers/_mac_timers` 的完整交接/坏 ACK/提前恢复/断连/超时（现有独立恢复、局部 clock/catch-up 与 synthetic hello lab 不能替代）。实际隔离、独立 review/exit、业务复核的完整墙钟/失败现场证据仍 NOT RUN。 |

### 时间窗口不是沿用 136 分钟

保留 1800s 单会话 hard cap、isolate 最少 1440s、exit 最少 1200s、Timer catch-up 最多 300s、fresh prewindow 最多 900s、原自然 Timer margin 120s。签名 original 的有效期最长 30min，隔离 grant 取 intent/witness/approval 的最早过期；因而从最早签发到 isolate 绑定至少保留 24min，理论上最多 6min 给剩余 witness/人工确认/SSH 等，实际按绝对截止时间更严格。不能靠增加总窗口、刷新旧 witness 或延长 grant 解决。独立 review 使用原历史有效时点，不复用旧 isolate grant 写操作；exit 审批另发新 nonce 与新限期。

仅作规划的保守墙钟预留为 35min Protection + 10min 双端制备 + 5×30min 全会话上限（preflight、witness、isolate、review、exit）+ 5×1min 交接 + 60min 独立应急/恢复余量 = 260min；未来需另审实际先后、每段硬限与自然 Timer 时钟，不能将 260min 当已经适配好的工具或执行授权。尤其 witness 后 6min 内准入约束必须单独验证；正常签名退出与独立应急恢复不能互相替代。本轮只读入库规划，不确定任何新现场日期。

### 下一批策略与当前最小修改

优先在不接任何生产 SSH profile、历史 root/信任材料的隔离 fixture 内补齐真实双向 wire + retained originals 的 signed Timer handoff 正常/负向组合验证；验证两个端点实际 helper、审批与持久 ACK 先于模拟手工 start、时钟/稳定读回及最终 ACK，且 bad ACK/提前 tick/断连/超时不伪造成功，不调用生产 writer 或 systemctl start；与已有 core 和真 SSH 试验明确区分、无需另建永久组件。通过 CI 后再提交正式写入 gate 改动、准确候选来源/重新布置、完整生产现场方案及故障退出矩阵给操作者单独审阅授权；不能在本批提前开始或默认获准。若隔离 fixture 无法满足真实平台条件，报告未证明项，不用替代假证据。

当前只在外置 `sanq_outer_field_prepare.py` 增补已 CLOSED 的 P6-D round `7cb5271deeb6c197cb699b9b`，新增 1 项回归验证历史 ID（包括原 plan digest）在进入 host action 前被拒绝；原四个 closed ID、原全部 pin、source 22 项、固定启动器、原预算及权限不变。该 helper 的现场副本未替换；新增回归尚未运行，须按 ci.yml 的 ops-checks 全 Release unittest、系统 Python 3.10 与 CPython 3.14.10 Linux fixture 实际 CI 验证。P6-D private archive 及现场所有原件保留。暂不改 signed protocol/生产 writer/installer/交付成员/sudoers/CI/依赖/DB，无生产操作；LIVE_MUTATION_ENABLED=False、canExecute=false、restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO，不晋级 main、不发布 Image。本地待审。


## 2027-01-02 UTC — R4-P6-D 真实新协议只读现场验收（FIELD_VERIFIED / CLOSED；文档本地待审）

**状态续记（覆盖下方旧“本地候选 / CI PENDING / FIELD PENDING”历史记录）：** [PR #3152](https://github.com/sanqin888/sanqinMVP/pull/3152) final head `94c41424357dd54fdf4ad0a88b5488e0cf65150f`、[CI #8038](https://github.com/sanqin888/sanqinMVP/actions/runs/53220942993) 实际 SUCCESS，合并 dev `20cf29f304fba6b11816667e4cf0f58e52b4ff0c`。外置 helper Git blob `d319f4c964991e37eacc59d7e7a0d4b28e4f1677` / 30696 bytes / SHA256 `3ec9110705c0bdb4a2bb11b3a330035c87e2bae51d09c3cd9f2219434d84c521`；PR #3151 新协议 22-source 合并 commit `d79bab797d598cc092fe870a2f43fce316d1374e`、新 manifest `1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e`。真实 Mac/VM preflight 正向 / exit 0、独立 Timer 恢复均成功；仅本轮封闭，无正式 signed witness/isolate/review/exit/install。

### 独立 Timer 调度变更（不是本轮 Protection 或恢复）

操作者另外明确授权三个 UTC 调度及允许可能的自动 catch-up。在正式新轮次前，原始 unit 和时钟/状态保存在 VM `/root/sanq-timer-schedule-20270102`；原三个 unit SHA 读回通过、原 APT vendor unit 保留。APT 两个 unit 的独立 drop-in 清除原 OnCalendar、取消随机延迟，分别固定 07:30 / 08:30 UTC；SanQ 自有 `/etc/systemd/system/sanq-backup.timer` 原 OnCalendar 为 03:30 America/Toronto，按 installer 仍禁止备份 Timer drop-in 的原约束独立归档后改为 09:30 UTC（旧 SHA `4c8554339b35562f0f8174cd20d3c3b32b69d80aee5ce313ff49453d2a729534`，新 SHA `26abde293246f89a4dbf1808c01d4ea939e75eeaa7b86975d043eb997fe383df`）。三者均保留 enabled、Persistent=yes，AccuracySec=1s。冬令时 02:30/03:30/04:30、夏令时 03:30/04:30/05:30；只变更计划触发，不保证前一个任务已经结束；对应 service 定义不变。

现场一次 stop 三 Timer、安装配置、daemon-reload、一次 start 三 Timer；`TIMER_SCHEDULE_APPLIED_PASS` 后 apt-daily 未新增触发，apt-daily-upgrade 与 sanq-backup 于 02:11:18Z 发生授权范围内自动 catch-up（分别 02:11:42Z、02:12:54Z rc0/idle），02:22:11Z 三者 active/waiting、service idle/success、无 job，next 07:30/08:30/09:30Z。未手动 start 升级/备份 service、未清除持久化 stamp。原 R3 只读工具独立复核 02:50:38Z 原始回执 SHA `fc542aca48fb4260388a70d69e9bc864d601c4ecdf28e58f117fc3aec54e7099`，11/11 + second readback 11/11、零 blocker；最新 backup batch 20270102_021118。相较 P6-A 原容器代际/Docker/原 ingress/sudo/备份 service 定义一致，rclone binary stamp 与路径/所有权/ACL 原严格规则通过；部分目录/配置文件时间戳（及 /home/ubuntu linkCount）存在观测差异，不宣称原配置字节不变，也未放宽任何门禁。该次只读观察不是本轮 fresh prewindow，catch-up 不替代正式 Protection 备份。

### 双端候选及旧入口保留

已另获归档/源刷新授权，独立私有 prep ZIP `SanQ-R4-P6D-prepare-20cf29f3.zip` SHA `cbcdf38bbead61ad6f197caef143f5d990836959968cb98e0de6971d172f6304`；只读盘点脚本 SHA `a3f8012821f5d27e2f6180a4eee4e087cb661be36f32e10b257eb4f680a5fea7`；外置 prepare/activate 工具 SHA `a23410814803ec360ca1abebc520a86ea6db0ec4aaa13096060faa0f58be01c3`，不是正式 launcher/Kit/受信源码成员。两端实际 `P6D_READONLY_MATERIAL_AUDIT_PASS`，原 P6-A source/config/scope/Protection/回执/签名信任、历史 reference、空白目的路径验证；P6-A 原 marker 也通过字节核验。两端 `P6D_CANDIDATE_PREPARED_PASS`（未激活），再各一次 no-replace rename 保留完整原根并激活已验证候选：Mac `~/.sanq-perimeter-entry.archive-d79bab79-p6a-1609c478`、VM `/opt/sanq/perimeter-entry.archive-d79bab79-p6a-1609c478`，旧 `.archive-3dd3d332-b3ed3797` reference 同样保留。两端 `P6A_ARCHIVE_AND_PRIOR_REFERENCE_PASS`、`P6D_ACTIVE_SOURCE_22_PASS`、`FIXED_LAUNCHER_AND_TRUST_PASS`、`P6D_ENTRY_SWITCH_PASS; LIVE_MUTATION_ENABLED False; NO_CONFIG_NO_ROUND_NO_SESSION`。固定 launcher SHA `8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1`，21 源及身份、信任、安全边界不变。

### 现场唯一新轮次及原始证据

| 项 | 实际观察 |
| --- | --- |
| Round ID | `7cb5271deeb6c197cb699b9b` |
| Plan SHA256 | `f6161f0ad3bec6e2b1ce502ae7fa98acfd4ed39c7c90fa37ec2887c72c9ed2a5` |
| UTC 窗口 / Protection stop | 2027-01-02 03:26:26–07:20:00 / 06:20:00；最迟 Protection/material/preflight 开始分别 05:04/05:39/05:49，首个自然 Timer 07:30 |
| 独立 AWS 手工快照 | `Sanq-AWS-FI-f8d971c5-pre-20270102-p6d-7cb5271d`，03:29:20.669Z，available、原实例、60 GB system disk、非 auto、无 attached disk |
| 初次 / 最终独立 witness SHA256（CloudShell/Mac 一致） | `9cf7d3ef31d1446b1a69bdbc16a63058877a81e816cff9b3535487b8e4cffaf8` / `449e98ccda8edaf4c1420c32d876a9e3ff4bb153e9f2fd069cabfcfd78b2f095` |
| Fresh prewindow SHA256 | `76fe28e7e9eee2df84370e93013c709dda2692c26dac12fcb31108cf10a49bcb`（15180 bytes，03:33:59Z，11/11 + second readback 11/11，零 blocker） |
| 生成 Protection 脚本 SHA256 | `df33678de4574111b24ab71b4e2868c578e84f0ef17e11c6d5ea80186adaf8f2`（生成/独立 Mac 读回一致） |
| 原 Protection canonical JSON SHA256 | `09603acee2bda1229136cc679e80c460f66caffc288eac3ce0f63d882a7047dc`（12273 bytes，03:44:52Z，batch 20270102_034301） |
| Scope SHA256（双端一致） | `5611b35eb55ecd4e57c5fcecb273b13e74f03b842511dc296cd408cbea46d3fd` |
| Config SHA256（双端一致） | `cd86bb3a9ee06d9b6adafbee5e0e4bbe6b8365d0780c8cfb11a6b46d9670afd8` |
| 独立 recovery paused clock SHA256 | `17f18c84784304666ffb6259a52a39e7297798589da0206a840c3231007f9f7c` |
| 独立 recovery after clock SHA256 | `bab5b04b2032c209882b9f6e211fb76f515da553db113c32be93bc318e7c282c` |

双方新 plan/precheck 通过，操作者明示停业及本轮独立授权（手工快照、独立 witness、严格 prewindow、一次 R3 Protection、双端 materialize、一次固定只读 preflight、独立 Timer 恢复）。原 builder 要求 prewindow 观测不晚于 witness，因此先建立并独立核同一快照，再 fresh prewindow 后独立追加只读 witness；不重建或覆盖快照。初次离线 build 和 arm 因 Mac Shell 残留 P6-A 的 prewindow SHA `a7c89a1d...` fail-closed；两份实际输入、字节数及 SHA 与已解码新回执一致，明确定位仅变量赋值错误，未生成脚本/未暂停 Timer/未消耗实际会话。保留失败输出，仅纠正变量并重新通过原门禁，03:41:31Z 尚在 fresh prewindow 15min 有效期内；生成脚本双 hash 相同、`R4_FIELD_ARM_PASS`（剩余到 stop 9477s）。没有复用旧轮次、降低指纹或绕过校验。

### 完整正向现场验收矩阵

| 验收 | 实测 |
| --- | --- |
| 原双锁、历史、retained、安装来源 | PASS；仍为原安装 source `f8d971c54d2d68949d5a718adbd46fd0fc063688` 与原 retain/Kit，不将新 entry source 冒充正式安装 source |
| R3 Protection | `F10_ROUND_PROTECTION_COMPLETE` / Mac PASS，三个 Timer 一次暂停、一次正常 backup service rc0、本地 DB/Config/Nginx 3/3、Config/Nginx 远端完整读取 2/2（4632/122013 bytes、SHA256 一致），DB `DEFERRED_BY_OPERATOR`，其他外围不变 |
| Materialize | 两端 `PROTECTION_BINDING_PASS` / `R4_FIELD_MATERIAL_PASS`；VM `PROTECTED_PAUSED_CLOCK_PASS`；Scope/Config SHA 完全一致 |
| 原固定 Mac launcher 真正交互 SSH/sudo | `ONE_MAC_PREFLIGHT_ATTEMPT; FIXED_LAUNCHER`；唯一正向 `{"canExecute":false,"liveMutationEnabled":false,"outcome":"READ_ONLY_PREFLIGHT_OBSERVED"}`，wall 12.525s、exit 0。新协议真实完整只读会话通过；未单独抓取实际 signed frame/ACK 原件，不能声称真实 review 或写阶段组合通过 |
| 独立 Timer 恢复 | `ORIGINAL_LOCKS_PASS`、`FOUNDATION_INIT_PASS`、`ORIGINAL_PERIMETER_BEFORE_PASS`、`TIMER_RESTORE_READY` 后操作者第二终端一次 start 三 Timer；三项均 `NO_NEW_TRIGGER_OBSERVED`、stableIdle=true、canExecute=false、restoreProven=false、`ORIGINAL_PERIMETER_UNCHANGED_PASS`、`INDEPENDENT_TIMER_RECOVERY_PASS` |

原始保护/Plan/Scope/Config/一次 attempt marker 在真实 Mac/VM 私有原位保留；本轮上传的 post-timer/prewindow/Protection 终端原件已解码并核查唯一 canonical evidence marker、SHA/绑定/2/2 远端回读及操作者提供的双端输出。离机私有证据包 `SanQ-R4-P6D-evidence-7cb5271d.zip` 已归档并通过 ZIP 逐成员字节读回（13 个成员，SHA256 `3e77fdfdaf268a30118911db67925229c94c01c71dca2d4a0dbc5ccf804ff1f4`）。三份上传终端记录、两份 AWS witness JSON 与实际 Protection 脚本均按原件字节保留；从终端标记提取的三份 canonical JSON 及重建 Plan 与现场摘要一致。两份独立见证分别于 03:31:45Z、03:36:27Z 观察同一快照，最终见证晚于 03:33:59Z fresh prewindow。使用原 builder 离线重建实际脚本时仅有 `PREWINDOW_PINS` 集合迭代引起的字典键顺序差异，映射一致且按原件键序重建后逐字节相同，未执行 Protection 脚本。会话和恢复回执为操作者提供的终端摘录；原 VM Timer 配置归档、Protection 现场原件、双端 Scope/Config 和已消费 attempt marker 原位保留，未声称全部导出。私人证据包不进入 Git，不包含密钥、凭据、备份或 DB 内容。Timer 调度变更原件另存上述 VM 私有 archive，不在 Git 存储原始备份、密钥或私有回执原文。

**本轮 FIELD_VERIFIED / CLOSED，不得重放；后续若复用准备工具必须另行审查并封闭此 round，独立新窗口及授权。** 实际前向修复已验，不代表 review、正式 witness/isolate/exit/install、完整隔离复业、signed Timer ACK/catch-up 或现场故障组合通过。原 `LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`、G5 NOT RUN、D4/Google Drive DB DEFERRED、PRODUCTION NO-GO 不变。不晋级 main、不发布 Image、不部署。此本地 `docs/runtime-r4-p6d-field-verified` 仅同步五份既有文档；不改 22 项受信源、正式安装器、固定交付成员、sudoers、依赖/DB、CI 或架构边界；未提交/推远端，待操作者审阅授权与实际 CI。

## 2027-01-01 — R4-P6-D 新协议现场准入准备（本地候选 / CI PENDING / FIELD PENDING）

### P6-C 合并及精确来源审计

[PR #3151](https://github.com/sanqin888/sanqinMVP/pull/3151) final head `84fc8e35e298ed20e3165110cb22b7fe74758135`，[主 CI #8036](https://github.com/sanqin888/sanqinMVP/actions/runs/53205942517) SUCCESS（适用作业成功，未受影响 lane 按范围跳过），[独立 hosted Jammy SSH/Ed25519 lab #3](https://github.com/sanqin888/sanqinMVP/actions/runs/53205942526) SUCCESS。逐项核实 14/14 原回执：preflight/review synthetic 正向均 signed result + finish + rc0 / 双 EOF；四个无效 hello ACK 均 helloAccepted=false、ackObserved=false，不进入结果阶段；原六个早期失败拒绝成功，nonzero/trailing 虽有 finish ack 仍拒绝客户端成功；不以 peer terminal 代替实际动作证明。14/14 intentPreserved=true、canExecute=false，最终 `R4_P6C_ISOLATED_SIGNED_HELLO_SSH_LAB_PASS; CAN_EXECUTE_FALSE`。已 squash merge dev `d79bab797d598cc092fe870a2f43fce316d1374e`。下方 P6-C 的 CI PENDING 为历史；只宣布非生产 signed transport lab PASS，实际新协议 FIELD PENDING。

从 GitHub 按两份完整 commit 取回 22 个源及独立 launcher 的原始 base64 blob；逐个重算 Git blob SHA-1（含 header/size）和 SHA256、按原 launcher canonical JSON（sorted keys、紧凑分隔、ASCII、单个 LF）重建 manifest；旧 manifest 精确匹配 P6-A 独立现场记录；最终合并 commit 的 22 项 source 与已核准的 PR head 一致，唯一变更为获授权 session_cli：

| 项 | P6-A 原件 | P6-D 新候选 |
| --- | --- | --- |
| entry sourceCommit | `6144cfc952039df6ee7bf33bb396645359a1c37c` | `d79bab797d598cc092fe870a2f43fce316d1374e` |
| 22-source manifest SHA256 | `d70e003fcec1b1b93cb77b2dfc450cdf5cfd69147af52c2588819da53d7fc783` | `1f397d21b8c3199ad6b20caefdd24b0d47950704eda62b246365855ac57dca2e` |
| session_cli Git blob | `e24468b6cdeba020e6128538c23087e74ce222eb` | `931737ae397634bf56668aef1272ef6ca2a9c7af` |
| session_cli SHA256 | `cde5f29b5cbc078db158d4b909be5e2d0cf879434ee2995dbc4a758e0b2075e9` | `539cef3cf70fb3a8fbffff7ce7749ff537884b4d972227c97cf3e8df09e5c7ed` |
| session_cli bytes | 31672 | 32915 |
| 其余 21 个源码及 launcher | Git blob / 原始 bytes SHA256 | 完全一致；launcher SHA256 仍 `8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1` |

本地分支 `fix/runtime-r4-p6d-field-repin` 仅更新外置 `ops/release/sanq_outer_field_prepare.py` 的 sourceCommit、manifest SHA 与 CLOSED_ROUNDS（新增已结束 `1609c47875f90a284eefe447`，其余三个原历史 round 保持）；plan/config schema、source loader、原可信 launcher、固定 SSH/签名、Protection 原安装 source `f8d971c54d2d68949d5a718adbd46fd0fc063688` 与 Retention/Kit/target/历史归档固定摘要、所有预算/DB/Timer/外围检查均不变。外置 helper 仍只调用原固定 Mac preflight；不添加现场归档/更新/删除或 Timer/Protection writer。三项新增离线回归固定 22 项 P6D_PINS Git bytes SHA256、重建并拒绝旧 manifest，拒绝新 round ID 但仍绑定旧 source commit/manifest 的 plan hash（在执行 host action 前），明确拒绝已结束 P6-A round；既有 17 项回归保留，由主 CI 系统 Python、3.10 和精确 Mac CPython 3.14.10 Linux fixture 运行；未在 MCP 执行测试，最终 head CI 待。以下为待授权操作方案，不是现场已执行记录。

### 新材料提前布置与原件保留方案（另批授权）

1. 先从 Git 按固定 `d79bab79` 独立取得 22 个源，不使用生产 checkout 或从当前现场 bytes 动态信任。规范 canonical manifest 的准确 22 项摘要见 `ops/release/tests/test_sanq_outer_field_prepare.py` 中已独立审核的 `P6D_PINS` 固定 fixture；其 canonical JSON 原始 SHA256 必须等于上表。新旧 manifest 不可混用；launcher bytes/身份/信任、原安装 baseline 不变。新版 field helper 本身必须待其单独 PR CI merge 后，从准确合并 commit 的 Git blob 取得并独立 SHA256/长度核准。提前把候选材料转移至双方私有暂存目录，不启动任何入口；对比清单、文件 metadata（无 symlink、普通单链接、owner 私有 mode）和摘要，不在受信目录外加载代码。
2. **先只读核原 P6-A 关闭状态，后单独获得归档/换源授权。** Mac `~/.sanq-perimeter-entry` 和 VM `/opt/sanq/perimeter-entry` 原入口及旧 sibling archive 必须保留；分别核旧 22-source manifest、launcher、原信任文件和目录/成员；P6-A config SHA `7d7f10998bfb92f4b9c69fbc1954ef94d5b326e11e832e61ef56277c6699d577`、scope SHA `c88aafbae64e00194e02066ec472961326173d7e185ed205200c39bdb94a3f0a`、原 Protection SHA `3ab6753919134189b42a84011ba29ab5792284fbecb1cbc43a0329b474b8c0e6`；候选 api/web 摘要仍为旧 config pin。Mac receipts 预期唯一 `preflight-attempt-1609c47875f90a284eefe447.json`，canonical bytes 由原 marker 合同及已核 scope/config 可独立重建（预期 228 bytes / SHA256 `433ec933d9df40d83d5d0030e17e6e6d774ca478d437950b56fcb1c090e02a33`，**尚未现场读回**）；VM receipts 预期为空（实际核验）；VM root Protection 目录及原 R3 历史/旧 archive 一律原位保留；原外围无新候选、无运行会话、三个 Timer active/waiting、对应服务 idle、无 queued jobs，需再次独立观察。未知目录或额外回执、root 原件变化、依赖状态不符均 STOP，不猜测或清理。
3. 获准后在尚未 fresh prewindow、无新会话的准备窗口内，按审阅后的固定步骤，将旧完整 entry 保留在独立不重名的 sibling archive（建议 suffix `.archive-d79bab79-p6a-1609c478`，须先确认两端目标不存在）；不删除、不覆盖旧 entry 或其他 archive。新入口从已核准私有暂存目录发布，仅新 manifest、准确 22 bytes、同 launcher、Mac 原公开 trust 文件/签名公钥、空 receipts；**不带入旧 config/round/marker，不复制 VM 私钥或改变 VM root trust 目录**。VM 私有 owner root:root；Mac 原 owner；目录 0700，受信文件保持只读或 0600、无可疑链接。原 fixed root 名与 SSH target/sudo 命令保持；Mac `.sanq-perimeter-entry.archive-3dd3d332-b3ed3797` / VM 同名旧 sibling 仍为 helper reference，不替换其 config/scope/candidates。实际归档/换源由操作者按现场只读盘点后获准的精确命令一次完成；如任一侧异常保留两边原件、不启动、不进行盲目逆转；不得把本地计划当成已完成或已授权生产写操作。两端升级/读回成功后方可用新版 helper；不允许旧入口与新入口混用。
4. 在 Protection 前完成所有文件上传、历史 archive 核验、签名 agent、固定 SSH/profile/identity、两端新 source manifest 与空白入口、时间同步和独立 Timer 时钟 precheck；先 `plan/precheck` 确认新随机 round、超过 136 分钟且避开三个 Timer 自然触发的窗口（仍保留原额外 Timer margin），再确认停业并获本轮新的现场 Protection/备份/Timer 暂停/独立恢复授权。AWS root 新手工 snapshot、只读 `sanq-operator` 独立观测、最后 fresh prewindow、`arm` 及一次原 R3 Protection、双端 materialize、原真实 Mac TTY 固定 SSH 启动器 preflight 取得 `READ_ONLY_PREFLIGHT_OBSERVED` 和 exit0、独立 recover（只在 TIMER_RESTORE_READY 后操作者一次 start 三 Timer）按原 P6-A 模板。新 helper 的 plan SHA 绑定新的 entry source commit/manifest，而 R3 历史/安装 source 不改。新计划种类仍为原 v1 schema，不扩大 authority。
5. 成功标准：两端 source/manifest/Scope/Config 精确一致、新协议真实 preflight 正向退出且 canExecute=false / liveMutationEnabled=false、独立 INDEPENDENT_TIMER_RECOVERY_PASS、原外围保持、证据完整归档。Review 正向仅 synthetic SSH lab，真实签名 isolate/review/exit 组合仍未验；不得提前解除 gate。所有异常保留原件，不重放，不放宽 rclone，不自动 start、不省略 recovery，不执行正式 witness/isolate/exit/install；D4/Drive DB DEFERRED、restoreProven=false、G5 NOT RUN、PRODUCTION NO-GO。P6-A 历史 FIELD_VERIFIED 不改，本批新协议 FIELD PENDING。未修改生产、未推送。


## 2027-01-01 — R4-P6-C 连续合法帧准入修复（已获单源实施授权 / 本地候选 / CI PENDING）

R4-P6-B 第二批 [PR #3150](https://github.com/sanqin888/sanqinMVP/pull/3150) 最终 head `eee02f7b70899d4c5adcfa797af3594ee8332547`，[主 CI #8034](https://github.com/sanqin888/sanqinMVP/actions/runs/53192995278) 十项任务 SUCCESS，[独立 real signed SSH lab #2](https://github.com/sanqin888/sanqinMVP/actions/runs/53192995212) SUCCESS：九个 case 逐项回执、9/9 intent preserved、九个 canExecute=false；normal 唯一成功（signed result + finish + rc0/EOF），6 个早期失败无 ack，nonzero / trailing 两项虽有 ack 仍拒绝客户端成功，kill-ssh 有独立 peer terminal 回执，最终 `R4_P6B_ISOLATED_SIGNED_SSH_LAB_PASS; CAN_EXECUTE_FALSE`。已 squash 合并 dev `93d0246f86c5db96ee4f9ba5b84486e9b7701c0d`。下述 P6-B CI PENDING 为历史。仅非生产真实 SSH/签名 transport fixture VERIFIED；不宣布实际 Mac/VM 写入或 signed exit FIELD_VERIFIED。

### 已定位的准入问题

`PipeFrames._io` (`ops/release/sanq_outer_public_exchange.py` 当前 94–103 行) 每次从字节流读取最多 4096 bytes，遇换行要求整个暂存 data 恰有一个换行且以换行结束。SSH/管道写入与读取边界不等价；两份单独正确发送的 canonical signed frame 若同一次读取到达，无论都有效或仅追加截断 tail，均 fail-closed 并锁定 failed。此前真实 lab #1 已观察 hello + 截断 tail 合并；**不是已观察生产两个合法帧失败**，但若合法相邻帧合并则可由代码确定拒绝，现役 P6-A 正向一次通过不消除这个风险。不能以 sleep、重试或仅扩大读取上限处理。

| 正式方向/阶段（P6-B 基线代码） | 因果边界审阅 |
| --- | --- |
| ready → signed request → hello | 双向交替，原 sudo stdin/固定身份不变。 |
| VM hello → preflight-result / review-result | 合法同方向连续发送；`run` 566–567、592–594 与 `_serve_vm` 379–393、405–412。客户端可能在 hello 读取时误拒绝；review 直接关系隔离后独立退出准入，列为实际组合前阻断。 |
| VM hello → witness / isolate / exit | 先等待 Mac intent / approval，本来已有对端回合，不额外加入 hello ACK，避免 Mac 同方向 ACK+intent/approval 新并帧。 |
| timer-review → timer-approval → timer-authorized → timer-observed → timer-observed-ack | timer-authorized 与 timer-observed 的正常回合由人工因果关系隔开：必须先在已认证 Mac 收到 durable ACK 并显示提示，才由第二 terminal 人工 start 三 Timer；VM 要求原暂停时钟、持锁、稳定 readback。提前恢复不是合法流程，不以此降低校验或新增自动 start。该签名组合仍须现场验。 |
| VM public challenge ↔ Mac public response → action-result → session-finish | 双向交替；Mac probes 期间 `check_idle` 禁止额外输入/EOF；最终 SSH rc0 和双 EOF 仍必需。 |

### 已获授权并完成本地最小修复

仅在 VM-first 的 preflight/review 引入一次已签因果屏障：VM hello 原 gate 字段加新鲜不可预测 helloNonce（24 hex，由 VM 每会话随机产生）；Mac 验完整 payload、入口/Scope/Config/VM/Mac nonce、签名及 gate，再回一份同 Wire common 绑定的 `hello-ack`，严格绑定 canonical hello payload 的 SHA256（含 helloNonce）；VM 验该回执后才进入对应 _serve_vm。其余三阶段保持既有 hello/intent/approval 交替。无需扩大现有 `PipeFrames` 的读取语义，不缓存/容忍任意超前 frame，不改变现有 Timer / public frame / 最终检查、硬时限及 fail latch。不同版本拒绝，无兼容回退。实现 `_vm_hello` / `_mac_hello` 直接接在原 `run` 的两个 Wire 入口；仅只读两阶段分别在 ACK 前、准入前检查 `channel.check_idle()`，继续使用既有 guard/deadline，不变更通用 Wire、PipeFrames 或签名 verifier。此 ack 不是 witness/approval、不会授写入或 START，不新增生产授权路径。

替代方案：① 改通用 byte-stream/parser 为缓冲后按行消费，必须同时重审所有 `check_idle`/签名相位/超前批准/尾部检查，影响面更广，不选；② 合并 hello 与 result，改变已有 gate/结果合同，或使用间隔延迟，均不选；③ 保持严格单帧并以双向 nonce 绑定来确保 VM-first 合法序列确实分隔，推荐。旧/错 nonce、错签名、错 phase/hash、缺/重复/超前 ack 或额外 bytes 在严格相位读取、idle 检查及最终检查时拒绝；不声称瞬时 idle 能观察未来到达的字节。无 sleep 或额外容忍策略。

**操作者已明确授权本次范围：** 仅修改原 22 项受信成员中的 `sanq_outer_session_cli.py` 的只读阶段传输合同（及必要的离线回归/真实 lab/doc）；不改变 22 成员集合、launcher 本身、`PipeFrames`、正式 installer、固定交付、sudoers、签名身份/namespace、R3 历史 pin、业务写入和依赖/DB。若需修改其他原 22 成员或原审批/Timer/写入合同另行审阅。实际风险是新旧入口不兼容，必须最终 merged source 独立审核更新两端 source manifest/config pins，并另获现场布置授权；现有 P6-A helper 固定 `6144cfc9` 与历史 manifest，**本次不自举或现场自算新 pin**，后续基于已合并准确 commit 再制备专用候选。旧轮次、原签名、恢复回执保留不重放。

本地新增 `ops/release/tests/test_sanq_outer_hello_turn.py` 九个 unittest 方法，真实匿名 pipe + 合成 HMAC signer：旧合法 hello/result 一次写入后严格同读拒绝及 failed latch；preflight/review 两端实际 helper + 紧随 ACK 的结果与 finish；新 nonce 和收到 ACK 前无 admission；错摘要、旧 challenge、缺/多/错型 payload、错 config/scope/VM nonce/session/phase/签名/kind、合并重复 ACK/超前 finish、预排旧 ACK、deadline/EOF、错误 hello gate/nonce/schema、在单帧读取后注入额外待处理 frame 两侧 idle 检查；原 witness/isolate/exit 的 hello 不加 ACK。P6-B 已有的截断/EOF、进程故障、原件只读回归继续保留。

`ops/release/sanq_outer_signed_transport_lab.py` 改用真实入口 `_vm_hello` / `_mac_hello`，删除 test-only `lab-fault-ready`；原九项不删，新增 review-normal 与四个实际 SSH/Ed25519 ACK 拒绝 case（missing、wrong-digest、wrong-binding、wrong-signer），共十四项。坏 ACK 只由实验客户端故意构造，VM 始终走真实 helper；非缺失的坏 ACK 必须在 stdin 保持打开时观察 peer 非零退出，且由 VM helper 实际拒绝原因生成单独 create-only rejection journal，逐项核对，避免 EOF 或无关错误冒充验证失败；独立私有 hello admission journal 必须缺失，既有 wire intent 保留、finish ack 缺失。其余 case 必须核实 hello admission 原件及发布标记；kill-ssh 在该合成原件完整写入与 readback 后实际杀本地 SSH 进程，未添加 wire barrier。正向 preflight/review 都须 signed result、finish、SSH rc0/双 EOF 与独立 terminal；仍是 synthetic body、不是生产 `_serve_vm` 业务路径。期望最终 `R4_P6C_ISOLATED_SIGNED_HELLO_SSH_LAB_PASS; CAN_EXECUTE_FALSE`。沿用同一专用 hosted Jammy workflow 和主 CI，均未运行，须对最终 head 逐项真实 SUCCESS 后才可进入新材料/现场准入。P6-A 历史 FIELD_VERIFIED 保持，新的协议/源须另获授权后进行全新 fresh Protection + 正向只读复验/独立 Timer 恢复，不能因停业复用保护。签名正式 isolate/review/exit 组合、业务/Timer ACK/catch-up、门禁变更仍另批授权；保持 `LIVE_MUTATION_ENABLED=False` / canExecute=false / restoreProven=false、G5 NOT RUN、D4/Drive DB DEFERRED、PRODUCTION NO-GO。本批已完成单一受信源、两个测试/lab 文件及两份文档的本地候选；MCP-workspace 不执行测试，未提交/推送、未运行生产命令，CI PENDING / 新协议 FIELD PENDING。

## 2027-01-01 — R4-P6-B 第二批：隔离真实 SSH / signed-wire 故障实验（本地待审）

第一批 [PR #3149](https://github.com/sanqin888/sanqinMVP/pull/3149) head `bc27ce13ccb9809d487e8f88433d95cd1aacae26` / [CI #8031](https://github.com/sanqin888/sanqinMVP/actions/runs/53180439627) SUCCESS：真实 POSIX fixture 所在两次完整 Release unittest discovery（默认 Python、CPython 3.10）、原 Mac CPython 3.14.10 Linux fixture、Runtime layout、C1 及适用 API/aggregate 均成功；已 squash 合并 dev `56576262bf2c9c5853284a768fb95c0d9d100ba5`。下方第一批 CI PENDING 记录为历史。

从该基线建立 `test/runtime-r4-p6b-signed-transport-lab`，新增独立 `ops/release/sanq_outer_signed_transport_lab.py` 与按路径触发的 `.github/workflows/runtime-r4-p6b-signed-ssh-lab.yml`（仅同仓库 PR → dev 的 GitHub-hosted Ubuntu 22.04 / 系统 CPython 3.10，8 min cap，checkout 精确 PR head，contents:read / persist-credentials:false）。不修改主 CI workflow 或固定发布成员，无新增依赖/安装包。仅在该 disposable runner 使用既有 OpenSSH；若工具缺失拒绝。必要时仅在该 runner 创建标准临时 `/run/sshd` 目录（不覆盖已有元数据）；以 sudo 启动有独立 hard timeout 的临时 sshd 子进程，不使用真实 sudoers 配置变更、systemd 服务或生产账户。

实验在 runner 私有 create-only 临时目录内生成四个不同的合成 Ed25519 key（host、SSH login、operator 签名、VM 签名），独立固定两个 allowed-signers bytes/SHA 与 host pin；仅 loopback 随机高端口，禁止 root login，当前无特权 runner user 及单一强制命令，禁止密码/转发/PTY/用户 RC，单独 sshd config、无生产 SSH/agent/生产身份/历史 Protection，实验私钥不进入日志/仓库/产物。复用已核准的 `_ssh_argv`（仅 lab 目的地址/用户/端口/身份/命令与移除 -n，仍关闭代理、ControlMaster、agent forwarding、本地命令）、`_stop_local`、`supervise_vm`、`PipeFrames`、`Wire`、实际 ssh-keygen detached signatures 与原 `PinnedMacOpenSSHVerifier`（两端均 public-byte verifier；非真实 VM root trust 或 Mac agent）。两端使用真实 OpenSSH 加密连接、canonical signed readiness/request/hello/result/finish、严格退出码与输出 EOF；scope/config 为独立 synthetic digest，状态原件位于自己的临时 journal，所有 `canExecute=false`，结果名称 SYNTHETIC_SIGNED_RESULT，非生产 READ_ONLY_PREFLIGHT_OBSERVED。原现场入口 main/run/_ssh（交互 sudo、实际 scope/config、Root trust/保护/业务 guard、签名隔离和安全退出）不执行。

| 实验 | 预期（未执行） |
| --- | --- |
| normal | 真实 signed 链路、SSH rc=0、双 EOF、合成 ack、peer terminal，才可报告 lab 正向成功。 |
| wrong-signer / wrong-binding | 真正的错误 Ed25519 signer 或已签错误 sessionNonce 被原 Wire 拒绝；无 ack、原 intent 完整。 |
| partial-frame / read-deadline | 真 SSH 截断或无响应的实际 pipe deadline；拒绝结果，peer 独立 UNKNOWN/拒绝，原件保留。 |
| drop-finish | 已收有效 signed result 后关闭 stdin，不发送 finish；无 ack、非零 SSH、不得报成功。 |
| kill-ssh | 已验证 hello/intent 后真实 SIGKILL 本地 SSH group；remote supervisor 的独立 terminal 证据必须可观察，不以客户端断开猜测远端清理。 |
| nonzero-after-finish / trailing-after-finish | 真签名结果、finish 及合成 ack 已存在，但非零 rc 或尾部额外 bytes 都不能给出成功。 |

每轮独立 synthetic case，拒绝覆盖原 intent，实际 peer terminal 用 create-only journal 独立记录，缺失证据直接 UNKNOWN/验收失败，不盲目重复。不声称普通进程/端口退出可以逆转外部已接受动作；leader 已退出的 `_stop_local` 一般 descendant 边界仍未证明（本真实 lab 的固定 SSH 选项明确无本地 proxy/helper），未修改源。Lab 的 fixture receipt 只输出非敏感摘要/结果，临时实验 key 与 SSH config 不归档；独立 daemon 180s timeout、workflow cap 与 teardown/loopback 端口退场检查。

**初次实验 CI 实况（PR #3150，lab run #1）：** normal / wrong-signer / wrong-binding 三项已正确观察；partial-frame 在接收 hello 阶段被原 PipeFrames 以 `unexpected extra public frame` 拒绝（SSH 传输合并了 hello 和紧随其后的截断字节）。这是合成故障注入时序没有独立划分，并同时暴露严格单帧读取存在批量数据/帧边界风险；不能把该次拒绝标为完整实验通过，也不放宽生产校验。本批修复只在六个紧接 hello 发后续消息/故障的 synthetic fixture 添加已签 `lab-fault-ready` 相位屏障，normal、无响应 deadline 与 kill-ssh 保持原时序；partial-frame 必须另有实际写入长度/hash 私有回执。保留原独立 run 失败记录，继续以修复后的最终 head 实际 CI 为门禁；生产正常连续合法帧可能合并的可用性边界仍待独立审阅，不能以 fixture 屏障当成生产协议修复。

**当前 CI PENDING（上方初次 lab 未全部通过）。** 必须核该精确 head 的主 CI 与新独立 workflow 均 SUCCESS（9 个 case 逐个正确回执及最终 `R4_P6B_ISOLATED_SIGNED_SSH_LAB_PASS; CAN_EXECUTE_FALSE`；失联/证据缺失或环境不符停止审阅）后，才可记录非生产 transport fixture 验收。它不是实际 Mac 3.14.10 / VM root/sudo 的完整正式会话故障组合、不是业务操作或 Timer ACK/catch-up 验收。真实跨端/guard 时钟、完整 signed isolate/exit 与正式 gate review 仍待且须独立用户授权。原 22 受信源码、固定 launcher、installer、sudoers、固定交付成员、依赖、DB、业务架构均不动；原轮次不重放，`LIVE_MUTATION_ENABLED=False`、`restoreProven=false`、G5 NOT RUN、D4/Google Drive DB DEFERRED、PRODUCTION NO-GO。本批已取得远端交付授权并创建 PR #3150，最终 head 仍待全部 CI 实际通过；无生产操作。

## 2027-01-01 — R4-P6-B 跨端 transport 故障准入（本地测试候选，CI PENDING）

P6-A 现场验收文档 [PR #3148](https://github.com/sanqin888/sanqinMVP/pull/3148) 最终 head `244d2309b78c780219dc453e892e1f9482583aec` / [CI #8029](https://github.com/sanqin888/sanqinMVP/actions/runs/53178985253) SUCCESS，docs-only scope 通过、九个不受影响 lane 跳过；已 squash 合并 dev `6fea3549f3569590edc870aae6191e06711e5905`，独立 dev push CI #8030 SUCCESS。下方 P6-A 的本地待审记录为历史状态。以该最新 dev 开始 P6-B；不重做 P6-A 正向或先前已验的真实 Nginx/Clover 原语。

本批先补齐非生产真实 OS transport 原语，而不是直接翻转 gate。新增 `ops/release/tests/test_sanq_outer_transport_processes.py`，11 个 unittest 方法（14 个独立 fixture 场景），不调用生产入口、不启动 SSH/sudo/systemd/Docker、不使用保护材料/实际签名身份；仅调用原有 `supervise_vm`、`_stop_local`、`PipeFrames` 和独立临时 Journal，真实 fork/setsid、pipe/EOF、信号、create-only 原始字节及有限生命期子进程。原 22 source、launcher、正式 installer、固定交付成员、sudoers、依赖、CI workflow 均不变，原可信 source/manifest 不需要因本批测试变化重新布置。无业务架构、依赖图、DB 或兼容登记变化。

| 非生产场景 | 预期可接受证据（目前未运行） |
| --- | --- |
| 正常 VM supervisor 控制组 | 正常退出 0，精确 intent/ack，双输出 EOF。 |
| 实际 stdin / stdout pipe 断开 | 非零 UNKNOWN，TERM/KILL 结束持有输出 fd 的合成子进程组，保持 intent 原字节，ack absent。 |
| 实际 hard deadline（fixture 4 秒，不改变正式 1800 秒） | 明确超时，拒绝成功，TERM/KILL；保留原件、不重复写 intent。 |
| supervisor SIGHUP / SIGTERM | 明确中断、非零及真实输出 EOF，保留原件；不是外部 systemd/Docker action 反向补偿。 |
| VM 子进程非零 / SIGKILL | 明确失败或 UNKNOWN，真实剩余子进程组清理、无 ack；原件 create-only 拒绝覆盖。 |
| Mac transport 本地停止 helper | 合成 live leader 和 descendant 均忽略 TERM 时，原 `_stop_local` 的 SIGKILL 路径使真实输出 EOF，leader 被 SIGKILL，非实际 SSH。 |
| 局部 frame + EOF、读 deadline、断写、idle 非预期 frame/EOF | 原 `PipeFrames` 拒绝；读/写失败后同 channel 拒绝重试；idle check 阻断，不宣称 idle 拒绝自身会设置 failure latch。 |

fixture 不使用 production 路径，Journal 限定测试自己的私有临时目录；合成 worker/descendant 各自至多 15 秒自然结束，即使清理回归也非长驻服务。真实 EOF 证明该 fixture 持有管道的本地进程不再保持 fd，不证明脱离进程组、远端 SSH 或 systemd/Docker 已接受的动作没有继续执行。静态审计另外确认 `sanq_deploy._stop_local` 只在 leader 仍运行时触发 killpg；若 leader 已退出或 TERM 后正常退出，不能从当前实现推导任何独立仍存活 descendant 均清理。此为未验证的边界，不是已发生的生产故障；本批不修改原 22 source。正式组合准入前必须确认受限实际 SSH 进程关系/退出语义，必要时另行授权最小修复并重新核准 source/manifest。

验证门禁：MCP-workspace 不运行测试。新增文件由现有 release unittest discovery 的默认 Python 和 CPython 3.10 lane 发现；在最终 head GitHub Actions 实际通过后才可记 CI 验收。Mac 3.14.10 真实本地复验、隔离非生产完整 SSH/签名 transport 故障组合、实际期限与 guard 时钟、完整 signed isolate/exit + Timer ACK/catch-up 等仍 NOT RUN；不能用真实本地 POSIX 原语代替完整协议现场。若后续执行完整非生产组合，使用隔离可丢弃环境和全新合成 trust/round，不接生产 SSH profile、历史 round 或 root 生产材料；禁止为测试修改现场 gate。对任何被接受但未知的动作，一律保留原件、无重播/自动补偿；不得凭进程退出宣布外围已恢复。

保持 `LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、PRODUCTION NO-GO。本批仅本地测试和文档，未提交远端/未执行任何生产操作；实际完整正向写会话及独立复业另批授权。

## 2027-01-01 — R4-P6-A 完整正向只读会话现场验收通过（FIELD_VERIFIED / CLOSED；文档本地待审）

源码准确基线 `dev@a61cd5aeb6306cd8f2f65c2c159238f65cbaef90`（[PR #3147](https://github.com/sanqin888/sanqinMVP/pull/3147)，[CI #8027](https://github.com/sanqin888/sanqinMVP/actions/runs/53096560404) SUCCESS）；新工具自身独立 Git blob `7873c9738db4559214954d76644a018204388e7f`、30609 bytes、SHA256 `a7f03d2c00211558637438d77ba568b73b8addd49e97b5bfb4d7be473ef5a741` 两端匹配。原 22 source/manifest/launcher/trust 均不改变，仍固定 `6144cfc952039df6ee7bf33bb396645359a1c37c`。以下现场结果来自操作者提交的真实终端回执、原件及独立离线字节/原 builder 验证，而非 MCP 代为执行生产命令；覆盖下方历史 PENDING 状态。

| 验收项 | 本轮准确证据 |
| --- | --- |
| 新计划与窗口 | round `1609c47875f90a284eefe447`；2027-01-01 17:15–22:00Z，Protection stop 21:00Z；plan SHA256 `680c65bd4c2efd14e3f6be50fad1156d83b36d128dc27006ea09711b8e8b90a5` 独立 canonical 核验。Protection/material/preflight 最晚准入分别 19:44/20:19/20:29Z（均 exclusive）；下次自然 Timer 最早 2027-01-02 03:27:34Z。 |
| 双端 precheck/arm | 实际 Mac CPython 3.14.10 与 VM 3.10.12；两端 `TRUSTED_SOURCE_22_PASS; LIVE_MUTATION_ENABLED False`、`R4_FIELD_PRECHECK_PASS; CAN_EXECUTE_FALSE`；原本地 signer、历史参考与 VM 双锁/历史及 Timer 预算通过；Mac `R4_FIELD_ARM_PASS; CAN_EXECUTE_FALSE`（距 stop 12626s）。首次 Mac precheck 因 agent 缺既有 operator signing identity 在 Protection 前拒绝；只重新载入原身份（3600s），未新建密钥或变更 trust，随后通过同一未消费计划。 |
| AWS 新保护点 | 操作者停业及本轮限定授权，AWS root 手工新建一次 `Sanq-AWS-FI-f8d971c5-pre-20270101-p6a-1609c478`，created 17:16:57.930Z；独立 `sanq-operator` 只读观测 17:23:23.461356Z，实例/原 ARN/region/running/单 60GB 系统盘/available/manual/无附加盘核验。正式 canonical AWS snapshot witness SHA `9b70266acd4d0e0ad5e30d7ce207d644d3d19ad8d229eb4fe7dd47b31cc72363`；fresh prewindow 后重观同一新快照满足原 builder 时序，未新建第二快照。 |
| Fresh prewindow | `ROUND2_PREWINDOW_READONLY_OBSERVED` 17:22:12Z，11/11 + second readback 11/11 PASS、无 blocker、严格 rclone 原完整指纹检查；从唯一 B64 marker 提取 canonical 15180 bytes，SHA `a7c89a1da84c27f1da5fc7f7a01d7b5d65ff0029f786ae45ff9e5e689350d96b` 与 Mac 一致。原 builder/prewindow SHA 分别 `da86ea85adae736ff988fa3cd2256d6bb173c636dbb19dfc09215cda4ab2e8e7`、`82568270aa54de0437113e8a2f19d799926167bf5a42f12a456b418d4f73278c` 与原归档独立一致。 |
| R3 Protection 脚本独立验真 | Mac 实际脚本 SHA `c439acb09207e7b46f947eb2625441beee5214359e5806c9b32d22146b54c100`；初次独立离线生成 SHA `3ef37e3b4787b428088ad34aa60ab1ebc8bed3c5658fdc9778037844893bdec4`，停止执行并取得操作者实际文件，AST 提取内嵌 root body/11 项 PREWINDOW_PINS 值完全相等，仅 set 遍历导致键排列不同；按实际键序重建整个文件，与 Mac 115248 bytes 逐字节相等，才核准实际脚本。不改 builder、不降低指纹、不重做 Protection。 |
| R3 Protection | `F10_ROUND_PROTECTION_COMPLETE`；round/window/source/Retain/Kit/target/prewindow/snapshot 绑定、一次 pause/一次 backup、batch `20270101_173223`、service 17:32:23–17:32:56Z、observed 17:33:01Z；本地 Config 4632B / DB 4631013B / Nginx 122013B 归档 3/3、gzip/newness/parity、Config/Nginx independent full readback 2/2；DB `DEFERRED_BY_OPERATOR`；原外围/containers/历史不变、三 Timer inactive/dead、Mac SSH exit 0。唯一 B64 canonical 12267 bytes SHA `3ab6753919134189b42a84011ba29ab5792284fbecb1cbc43a0329b474b8c0e6`，独立原 builder `validate_protection` PASS。 |
| 两端 materialize | `PROTECTION_BINDING_PASS / R4_FIELD_MATERIAL_PASS`，VM `PROTECTED_PAUSED_CLOCK_PASS`；同 Scope SHA `c88aafbae64e00194e02066ec472961326173d7e185ed205200c39bdb94a3f0a`，同 Config SHA `7d7f10998bfb92f4b9c69fbc1954ef94d5b326e11e832e61ef56277c6699d577`。原 create-only 私有材料保持，不写 live Nginx candidate。 |
| 完整正向只读会话 | Mac 真实 TTY `ONE_MAC_PREFLIGHT_ATTEMPT; FIXED_LAUNCHER`，原固定 SSH/sudo 单次确认、原完整 signed readiness/request/hello/result/ack 及正常退出，`{"canExecute":false,"liveMutationEnabled":false,"outcome":"READ_ONLY_PREFLIGHT_OBSERVED"}`、`PREFLIGHT_EXIT_CODE=0`。整体 wall 12.405s（user 0.630s/sys 0.208s），低于 1800s hard cap；不代表每个 guard 的独立耗时或故障/断线组合已验。 |
| 独立 Timer 恢复 | `ORIGINAL_LOCKS_PASS / FOUNDATION_INIT_PASS / ORIGINAL_PERIMETER_BEFORE_PASS / TIMER_RESTORE_READY`；独立观察原暂停 clock + 操作者第二 terminal 固定 start 三 Timer 一次；before SHA `acf1bf5fa543ede23e4f34444d90b3c5be3cd59c4631d8e2aace34aa803694be`，after SHA `42573da41f1e086fffc28bcf6d13b00ee57eb30071604c12a67b8fe47603b2b5`；三个 `NO_NEW_TRIGGER_OBSERVED`，`stableIdle=true`、`canExecute=false` / `restoreProven=false`，`ORIGINAL_PERIMETER_UNCHANGED_PASS / INDEPENDENT_TIMER_RECOVERY_PASS`。未观察新增触发，不声称没有漏跑，不是 signed exit 或恢复快照证明。 |

证据归档：私有 `SanQ-R4-P6A-evidence-1609c478.zip`（79755 bytes，SHA256 `c3ac4a22825c03a7b5b83f7a1e57711d7912b0c3ef8c90609958a50e1e975c94`），含上传的两份终端记录不改字节、AWS witness、实际 Protection 脚本、提取的 canonical prewindow/Protection/plan、操作者发回的选定终端回执转录及 8 个成员摘要索引；ZIP 9 件完整读回。不是 VM 文件系统原件导出；Mac/VM 私有 scope/config/attempt marker、root 原 Protection 等仍原位保留，未清理、移走或覆盖，仅留摘要，不将真实生产原件/密钥或 sudo 口令写入 Git。此轮已结束且禁止重放；后续若需腾空入口，独立授权后归档，不能自动删除或复用本轮材料。

**最高实际状态：R4-P6-A FIELD_VERIFIED / CLOSED，完整正向 preflight 已取得，独立 Timer recovery 已通过；全 R4 组合与正式首装仍 PRODUCTION NO-GO。** `LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`；正式 signed witness/isolate/exit、P4-A/B/C 完整实际隔离/复业组合、故障/断线组合、G5 NOT RUN、D4/Google Drive DB DEFERRED 均未提前执行。正式 installer、固定交付成员、sudoers、原 22 项 source、依赖、DB、业务架构/依赖图/兼容登记均无变更。本批只更新五份验收/架构/工作日志文档，未提交远端；后续另获授权，不在本批开始。



## 2027-01-01 — R4-P6-A 现场准备收口（本地待审，正向会话仍待验）

准确开发基线 `dev@605c5c457be4994d8443637ec9779e3ff115c0dc`（P5 文档 PR #3146）；实际已审核并布置的 22 项 source 仍为 `6144cfc952039df6ee7bf33bb396645359a1c37c`，manifest/launcher/trust 原件均不变。本批不修改 22 项 source、launcher、正式 installer、固定交付成员、sudoers、SSH profile、依赖或 DB。仅在 Runtime/Ops 原边界新增与现役入口分离的现场准备辅助件 `ops/release/sanq_outer_field_prepare.py`、离线测试及文档；不加入 Kit、Bootstrap、Runtime、Mac 固定交付、22 source manifest 或固定远端启动命令。不存在新的 production 授权路径。CI PENDING、正式正向 preflight PENDING、G5 NOT RUN、D4/Google Drive DB DEFERRED、PRODUCTION NO-GO；未推送、未改生产。

### P6-A 已结束轮次现场证据（操作者回执，非本次重做）

| 项目 | 实际证据 |
| --- | --- |
| 初次 Protection `b2a0675277bfa9b7dfff7ac9` | AWS root 手工创建快照；只读 `sanq-operator` 见证。完整 precheck 在 rclone fingerprint 不一致停止，`timerStopIssued=false`、`backupInvocationIssued=false`，不重试已结束轮次。已审前后元数据投影显示 /home/ubuntu 目录 mtime/ctime 两字段变化可解释 fingerprint 差异（旧 `b0a7f65862c7df58042d43524dabfad477eeb1787ca39222e29a88cc5749f555`、新 `7a6f579d9fd8ee3e92c5da05452c1d41d6d0998cf34402a152ce473918886f4d`）；不能据此断定变化原因或弱化其它身份检查，未导出配置内容。 |
| 新 round `59c5a0f2bb6d27cba8b1adce` | 独立重新观测同一新鲜可用快照（原件 `Sanq-AWS-FI-f8d971c5-pre-20270101-p6a-b2a06752`、created 03:37:24.340Z），只读 reobserved witness SHA `69c6d344cec5f8b94a4f9c0ece07e633ac4c4260731cddf2e4ddc8e01c8d4acb`，无第二次 AWS mutation；重新采集 prewindow SHA `a69ada09db22e985e9c6e21e00728af0debecc0122748050adc18be631e610b2`、11/11 + second readback PASS。 |
| Protection | `F10_ROUND_PROTECTION_COMPLETE`，原件 SHA256 `cc9ff525064df4db08c85f06d16b8041acd20629708a41ed7adff1b206f34488`（本次前序已按 bytes 与原构建器 validate_protection 核验）；batch `20270101_034843`、observed `03:49:02Z`；pause 1、backup 1、三份本地归档完整、Config/Nginx 独立 full readback 2/2；DB `DEFERRED_BY_OPERATOR`。原进程/配置/历史归档不变，未隔离、未装 grant、未 INSTALL。 |
| 预算 fail-closed | 窗口 2027-01-01 03:31–06:10Z，Protection stop 05:10Z。Mac/VM 在新轮次材料第一次预算检查 `insufficient session budget` 停止，VM 05:16Z 已超过 stop；没有创建新 round/config；没有启动正向会话。此前准备/人工传输开销未充分计入预窗口计划。 |
| 独立恢复 | 初次临时 observer 错将 R3 文件名键 `sanq-api.conf` / `sanq-web.conf` 与 R4 role 键 `api` / `web` 直接比较，拒绝在 start 前；后续一次终端长段粘贴未完整运行至 ready。固定独立文件 SHA256 `e0cdf484ca03b6218e77059d15b473aad516183b88534829f302f3983d08ea81` 两端转移及 VM exact-byte check 后，`ORIGINAL_LOCKS_PASS / FOUNDATION_INIT_PASS / ORIGINAL_PERIMETER_BEFORE_PASS / TIMER_RESTORE_READY`。操作者另 Terminal 只 start 三 Timer 一次，before SHA `0a99c8508e7006ed69b3e81f5ca7fcb64151932eacff723c8eda3d25ba74426d`、after SHA `e70941f526ab2e64e66f3637a334fdb2c078f5b810d838f2767782915ea5ca03`，三个 `NO_NEW_TRIGGER_OBSERVED`、`stableIdle=true`、`ORIGINAL_PERIMETER_UNCHANGED_PASS / INDEPENDENT_TIMER_RECOVERY_PASS`；无额外手工备份。 |

三个历史 round（包括先前 P4-C `b3ed3797f1e6c933aa3d0a67`）禁止作为新轮次重放。恢复观察只证明所见稳定 idle 及原外围不变，不证明没有漏跑，不是签名隔离后独立 exit 或 snapshot restore；`canExecute=false`、`restoreProven=false`。不得把新鲜 Protection 或安全恢复标记为完整正向 preflight 成功。

### 固定辅助工具与下一窗口的顺序

本次辅助工具是独立的、操作者先核准自身 SHA 的 **P6-A 专用** 现场候选，确切硬编码已审 source/manifest/launcher/历史 config/scope/候选 bytes 与 trust pins。新一轮唯一 24 hex ID 与 UTC 时间由操作者在窗口前确定；`plan` 生成 canonical 非授权计划与 SHA/三个最晚准入时间；其它子命令必须输入相同计划参数及独立核准计划 SHA。历史候选仅为此次 preflight 的固定参考，不宣称新轮次 Nginx 私有 preview/实际隔离已验证。下一轮不允许自动把其它 Git head 或生产文件重新计算出的未知 pin 当可信输入；如果 source 或既有 trust/pin 发生变化，另批审阅。

预算（严格小于截止，均为保守准入分配，不是测得全链路耗时）：

- 原 R3 `protectionStopUtc = windowEndUtc-3600s`；Scope end 固定为该 stop、最长 Scope 8h。
- Protection 2100s（原 R3 pre-change 下限）+ 两端制备 600s + 固定 launcher 1800s + 交接余量 60s = **4560s**，在 Protection 前还须完整剩余；总窗口最少严格超过 8160s（2h16m）。材料布置至少还剩 2460s，启动只读 preflight 至少还剩 1860s；不延长原 1800s hard cap。
- VM precheck 与 Mac arm 检查下一自然 Timer，windowEnd 至少提前 120s；clock 必须三 Timer active/waiting、策略不变、三 service idle/success、无目标 queued job。Mac arm 要求完整原 prewindow 11/11 + second readback 全 PASS、观察时间距当前 ≤15min 且不在未来，原 builder 仍独立校验 snapshot/R3 准入。上述 arm 是额外人工入口前置门禁，不替代或修改旧外置 Protection 内部 2100s 原检查；在实际输入 PROTECT-DEFER-DB 前再次核当前时间，超过 helper 显示的最晚时间必须停止、不得靠早先 arm PASS 延期。禁止自动执行 Protection、自动确认或嵌入通用远端 shell。
- 现场所有文件传输、VM 交互式准备、历史归档、原 SSH/source/agent/两端 local signer 检查都安排在 fresh prewindow **之前**。在新 prewindow 与 Protection 之间不再打开或操作 VM 交互 terminal、scp、在 /home/ubuntu 新建/删除文件或修改 shell 历史。Mac 仅离线准备原 builder、收取 AWS 只读见证并在本机 arm；仍由原 prewindow/Protection 比对完整 rclone metadata fingerprint（不剥离目录时间戳、不自证新 pin、不改外置模板）。若仍漂移，按原 fail-closed/NO RETRY；核实无 timer/backup action 后另批新 round 重新观测，不自动绕过。
- 可靠交付：在最终合并准确 commit 上审阅 helper 源与 SHA，从可信 Git blob 准备完整文件，提前转移到 VM 用户私有 staging；独立 SHA 捕获 bytes 后才 exec，以免粘贴/部分传输/用户可写路径的未知代码用于 root。Mac 侧不要重定向 stdin（原 sudo/SSH 要求真实控制终端）；VM 可经 stdin 捕获已审核文件。下一现场前重新添加既有（非新生成）签名/SSH agent identity，验证实际可用。以下示例仅供未来另获现场授权后使用；本地候选尚不可部署。

### 操作模板（未来获授权窗口，不是本次生产命令）

在 Mac 从最终已审 dev Git commit 取得 source helper（先独立核准实际文件 SHA256）；上传 VM 用户私有 staging 在 prewindow 前完成，使用已经授权及已认证的 SSH 通道，不改变既有固定 preflight SSH profile。若传输失败/哈希不等/已存在文件，一律停止核对，不覆盖、不凭下载内容自行重算可信 pin。

Mac Terminal 先建立捕获准确字节的入口函数，保留真实 stdin：
```bash
FIELD="$HOME/Downloads/sanq_outer_field_prepare.py"
FIELD_SHA='<独立审核的最终 helper SHA256>'
PY="/Library/Frameworks/Python.framework/Versions/3.14/bin/python3.14"
r4field() {
  "$PY" -I -S -B -c '
import hashlib, sys
p, expected = sys.argv[1:3]
del sys.argv[1:3]
with open(p, "rb") as f:
    raw = f.read(131073)
if not 0 < len(raw) <= 131072 or hashlib.sha256(raw).hexdigest() != expected:
    raise SystemExit("FIELD_HELPER_SHA256_MISMATCH")
exec(compile(raw, "<reviewed field helper>", "exec"), {"__name__":"__main__"})
' "$FIELD" "$FIELD_SHA" "$@"
}
```

在 VM（已提前存入的普通用户私有文件）使用独立 SHA 捕获后 root exec，不从用户可写 checkout 导入源码，不在 root 下运行 Git：
```bash
FIELD="$HOME/sanq_outer_field_prepare.py"
FIELD_SHA='<相同独立审核的最终 helper SHA256>'
r4field() {
  sudo /usr/bin/python3 -I -S -B -c '
import hashlib, sys
expected = sys.argv.pop(1)
raw = sys.stdin.buffer.read(131073)
if not 0 < len(raw) <= 131072 or hashlib.sha256(raw).hexdigest() != expected:
    raise SystemExit("FIELD_HELPER_SHA256_MISMATCH")
exec(compile(raw, "<reviewed field helper>", "exec"), {"__name__":"__main__"})
' "$FIELD_SHA" "$@" < "$FIELD"
}
```

1. 两端在 prewindow 前设置同一 `PLAN_ARGS=(--round-id "$ROUND_ID" --start-utc "$WINDOW_START" --end-utc "$WINDOW_END")`；新窗口实际日期/时间、原 next Timer、停业、fresh Protection/一次备份/独立恢复仍须用户逐轮授权。Mac 运行 `r4field plan "${PLAN_ARGS[@]}"`，记录 `PLAN_SHA256` 及三个 UTC cutoff；plan 不读生产、不创建文件、不授权。
2. 两端分别 `r4field precheck "${PLAN_ARGS[@]}" --plan-sha256 "$PLAN_SHA256"`，核 source、旧归档精确候选、trust/local signer（固定 `canExecute=false` 的本地非授权签名检查，原 namespace，签名不输出/不持久化）、新 round/config/receipts absent、Mac 固定 SSH target/host/agent，VM 原历史/双锁、root round/candidate absent、Timer 时钟及预算。必须双方 PASS；这不是双端 signed session，也不替代原窗口前固定 SSH/sudo transport 验证。
3. 使用已有精确 F10 prewindow/Protection 外置工具、AWS root 手工快照 + read-only sanq-operator 独立 witness（无 IAM 修改），按原合同取得本轮 prewindow / snapshot evidence。设置 `PREWINDOW_SHA256`、`SNAPSHOT_SHA256`；离线用原 builder 制作同 round/window 的 Protection 脚本，明确 `--db-readback deferred`。紧接着仅 Mac `r4field arm "${PLAN_ARGS[@]}" --plan-sha256 "$PLAN_SHA256" --prewindow-file "$PREWINDOW_BASENAME" --prewindow-sha256 "$PREWINDOW_SHA256"`；须 `R4_FIELD_ARM_PASS; CAN_EXECUTE_FALSE`，不是授权。实际 Protection 仍需单独人工批准/原 PROTECT-DEFER-DB 确认且未越 cutoff；执行一次。snapshot 原件仍由原 builder 验证；fresh prewindow 后不再操作 VM 用户目录直到 Protection 返回。
4. 完整 Protection PASS 后用原 builder extract，独立核验 canonical 结果及 `PROTECTION_SHA256`。两端设置 `BIND_ARGS=(--prewindow-sha256 "$PREWINDOW_SHA256" --snapshot-sha256 "$SNAPSHOT_SHA256" --protection-sha256 "$PROTECTION_SHA256")`。两端 `r4field materialize "${PLAN_ARGS[@]}" --plan-sha256 "$PLAN_SHA256" "${BIND_ARGS[@]}"`；Mac 另加 `--protection-file "$PROTECTION_BASENAME"`（仅 Downloads 的 JSON basename），VM 只能使用原固定 root Protection。绑定时间/round/source/Retain/Kit/target/prewindow/snapshot digest、DEFERRED 策略及已存在原 R3 Protection；VM 在原双锁内验证原外围、精确暂停 clock、root Protection；create-only 私有 round/候选/原 Protection（Mac）并验证 bytes，config 最后发布，部分失败不清理/不重试。双端输出 `SCOPE_SHA256`、`CONFIG_SHA256` 必须完全一致，双方 `R4_FIELD_MATERIAL_PASS` 才能进入下一步。无新的 live Nginx candidate、无 signed witness/approval。
5. 只在 Mac 真实 TTY 运行一次 `time r4field preflight "${PLAN_ARGS[@]}" --plan-sha256 "$PLAN_SHA256" "${BIND_ARGS[@]}" --peer-config-sha256 "$VM_CONFIG_SHA256"`。Mac 独立重读完整私有 material 与 VM readback config digest、agent、原预算；在 Mac receipts 下 create-only 本地 attempt 原件（非 signed grant，失败/未知也不自动重放），随后 exec **原固定** `sanq_outer_launch.py mac preflight`，不引入第二 SSH writer 或远端任意参数。真正的双方 signed readiness/req/hello/result/ack + SSH exit 仍须由原 launcher 完成。唯一成功结果 `{"canExecute":false,"liveMutationEnabled":false,"outcome":"READ_ONLY_PREFLIGHT_OBSERVED"}` 和退出 0；记录实际 wall elapsed。直接绕过 helper 手动重启原入口不符合本次合同。
6. **不论 preflight 完成或停止，只要本轮完整 Protection 已暂停 Timer，且没有发生外围隔离或消费 witness/isolate/exit 授权性原件**，在 VM 用同 plan/bind 运行 `r4field recover "${PLAN_ARGS[@]}" --plan-sha256 "$PLAN_SHA256" "${BIND_ARGS[@]}"`，不受已过期 Scope 的正向时间准入限制。它不从 config/round 取得 authority，允许原材料缺失或 safe partial 持久状态（保留、不修复、不加载）；不允许 VM signed receipts、新 live 候选、原外围漂移。使用准确 root Protection、原双锁与只读 Foundation 的 resumed-state 模式、实际 R4 role link 与 R3 文件名映射、三 Timer 精确暂停 clock；只在 `TIMER_RESTORE_READY` 后，操作者第二 VM terminal 按原固定命令 start 三 Timer 一次（见本文件下文），等待最多 300s，原 `wait_catch_up` 稳定 idle、trigger/service 配对及最后外围/Foundation 重读。`INDEPENDENT_TIMER_RECOVERY_PASS` 是独立观察而非 signed exit；无 `restoreProven` 或其它授权。已 active、partial/unknown 服务、异常 receipt 或因 Protection 自身 STOP/UNKNOWN 而没有完整 root Protection 时 observer 拒绝，先独立只读核实际状态，不自动 start、不重试，不伪造成功 receipt。保留当轮全部材料，后续独立授权归档/腾空，不自动删除。

新增聚焦离线回归覆盖预算边界/自然 Timer/rclone prewindow 拒绝/旧轮拒绝/精确输入和 candidate/跨端同 scope-config/partial create-only/真实 role link/恢复 ready 与原 clock/本地 one-shot attempt/固定 exec 与 tty/peer digest。MCP-workspace 不开放 test/lint/build；17 项新回归由现有 `ops-checks` 全 release unittest（系统 Python 及 3.10）权威运行；现有精确 CPython 3.14.10 离线 Mac fixture lane 追加本测试文件，不削减原有检查。不把候选源码静态审阅或此前专项/恢复回执当作新工具已现场通过；下一窗口仍只执行 P6-A 完整正向 preflight，并另行授权，不提前开始 witness/isolate/exit/G5/D4。

> 2026-12-31（America/Toronto；UTC 已跨至 2027-01-01）｜R4-P5-C `SOURCE_MERGED / CI_SUCCESS / LOG_ANCHOR_FIELD_VERIFIED`；R4 `FULL_POSITIVE_PREFLIGHT_PENDING / FULL_FIELD_COMBINATION_NOT_RUN / PRODUCTION_NO_GO`。准确已审核源码 `dev@6144cfc952039df6ee7bf33bb396645359a1c37c`（PR #3145、[CI #8023](https://github.com/sanqin888/sanqinMVP/actions/runs/53050084488) SUCCESS）；本轮仅归档证据、同步验收状态及剩余检查，不修改执行器或生产权限、不重放旧轮次、不解除生产 gate。

## 2026-12-31 — R4-P5 阶段收口审计（专项通过，完整会话待验）

证据分级：CI 为准确 PR head `a1671dcf245178eed92b8bb2d7abcc2725c37f5a` 的 Actions 实际 SUCCESS；以下生产现场是操作者提交的终端回执及预窗口原件的审阅，不是本次文档审计重新执行 VM。P5-C 合并前后仅四个独立外层源码模块、聚焦测试与文档变化，固定 launcher、正式 installer、固定交付成员、sudoers、依赖和 DB 不变。

### 新版源、签名/传输与历史证据

| 项目 | 准确证据 / 结论 |
| --- | --- |
| 两端源 | Mac/VM 均 `R4_P5C_SOURCE_REFRESH_PASS`、`SOURCE_FILES_PASS 22`；source commit `6144cfc952039df6ee7bf33bb396645359a1c37c`；manifest SHA256 `d70e003fcec1b1b93cb77b2dfc450cdf5cfd69147af52c2588819da53d7fc783`；launcher SHA256 `8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1`（不变）。旧 entry 私有归档保留；新 entry 无 config/round，未启动会话。 |
| 信任原件 | operator allowed-signers SHA256 `aa764b09b5f47b4f100b199c84cefe7273cc9f8983e13c37b9f41d5c52419971`；VM witness SHA256 `e075dd53175cb072dd1f0eb9db818398e49ff38a8219ea20d28bb2305e908d07`；SSH Ed25519 host blob SHA256 `9c0e353a0419ab81c34f630e1e367d99a4daeca247a7baae81ee261f64dfb522`。与原 prewindow 核准值相同，原双方实际签/验签、错误 signer 拒绝有效；不保存签名私钥、sudo 密码或 probe token。 |
| 新版固定 SSH | `TRUSTED_SOURCE_PASS`、`FIXED_SSH_PROFILE_PASS`、`FIXED_SSH_IDENTITY_SELECTION_PASS`、`FIXED_SSH_SUDO_LAUNCHER_PASS`、`ABSENT_CONFIG_REJECTION_PASS`、`R4_P5C_PREWINDOW_TRANSPORT_PASS`。此前 SCP publickey 失败未导致放宽 SSH；新源布置回执及后续固定 transport PASS，不能推导完整签名 pipe 或全过程预算通过。 |
| 历史与原保护 | 旧 P4-C `FULL_R3_HISTORY_PASS`、R3 Protection、锁和 foundation 通过；本轮仅按已核准旧 scope/Protection 摘要静态绑定历史身份（下节），不重新认证全套当前隔离前置，也不续期/重签旧轮次。 |

### 新一轮未进入 Protection

操作者明确确认持续停业，决定复用既有快照与备份作历史参考，不再新建快照/执行备份/暂停 Timer。准备阶段曾报告 `MAC PREPARATION STOP: ClientError`，随后只读 prewindow 原件 `SanQ-F10-P5-prewindow-ab467704-a2.json` SHA256 `bd6b8a1d929878390bfb5ead06f0823360c46ce1a953121a0c1bc5e1830fce75` 经本次审阅按文件 bytes 复核；`observedUtc=2027-01-01T03:07:29Z`、`ROUND2_PREWINDOW_READONLY_OBSERVED`、11/11 checks 与 secondReadback 均 PASS；当时下一 apt-daily-upgrade Timer 为 06:16:15Z、backup 08:30:00Z、apt-daily 10:31:22Z。上述只是当时只读时钟，不能作为未来窗口预算。原件明确 `freshSnapshotVerified=false`、`freshBackupExecutionPerformed=false`、`freshRemoteReadbackProven=false`、`hostPreflightComplete=false`、`canExecute=false`、`restoreProven=false`。本次不将该准备编号或旧 Protection 重新用于实际执行授权；无新 Protection / 完整会话。

### 新版真实 log_anchor 专项验收（FIELD_VERIFIED）

VM 以 root 及 CPython `-I -S -B` 只读专项命令运行，先独立核准 launcher SHA 和全部 22 source bytes / 目录成员，使用实际新版 SourceLoader，核原归档 config/scope/Protection 摘要（旧轮次见下节），调用现有 `read_protection` / `derive_protection` 提取原 `LivePins`；通过 `LiveReadOnlyProbe(scope, original.pins).runner` 调用实际 `sanq_outer_tagged_http.log_anchor(runner, pins)`。这不是完整入口，不调用 `main`、witness/isolate/exit、完整 foundation、HTTP requests 或 Timer 写操作，也不创建轮次/回执。

操作者原始专项终端回执（仅无秘密状态投影）：

```text
NEW_TRUSTED_SOURCE_22_PASS
LIVE_MUTATION_ENABLED False
HISTORICAL_PROTECTION_BINDING_PASS
PROTECTION_READ_ONLY True
PROTECTED_NGINX_MASTER_PID 3005254
TIMERS_ACTIVE_BEFORE_PASS
CALLING_REAL_LOG_ANCHOR
LOG_ANCHOR_PASS
ACCESS_LOG_DEVICE 66305
ACCESS_LOG_INODE 1291147
NGINX_MASTER_PID 3005254
NGINX_LOG_WRITER_BINDING_PASS
TIMERS_STATE_UNCHANGED_PASS
ORIGINAL_PROTECTION_UNCHANGED_PASS
CONFIG_AND_ROUND_ABSENT_PASS
canExecute False
restoreProven False
ELAPSED_SECONDS 0.205
R4_P5C_LOG_ANCHOR_FIELD_PASS
```

独立现场 inventory 同时已观察 `SYSLOG_GID 111`、`SYSLOG_PRIMARY_GID 111`、`SYSLOG_SUPPLEMENTARY_MEMBERS []`、`SYSLOG_PRIMARY_MEMBERS ['syslog']`、`MATCHING_APPEND_FDS ['11']` 与 `NGINX_MASTER_LOG_BINDING_PASS True`；上面实际源码再核同受保护 Nginx Master PID 3005254、同 device 66305/inode 1291147，并由回执验证 writer InvocationID 与 original 相同。实际源码的目录链、路径及写入 FD 校验通过，原 `untrusted Nginx log parent` 阻断修复现场通过；未 chmod/chown、未改用户/组、未重载 Nginx、未停/启 Clover/Docker。0.205s 为整个独立专项命令经过时间，不是单函数精确耗时，更不是完整 SSH 会话、admission 或隔离/退出预算。三个 Timer 的 active/waiting、enabled、NeedDaemonReload=no 前后读取相同，本次只是状态观察，不是新的 catch-up/漏跑证明。旧 Protection readback 不变与新 config/round/receipt 缺失再次核对。没有原始日志或 secret 入库。

### 收口边界与下一次准入

- 正向 preflight 尚未通过（旧轮次在 LOG_ANCHOR 停止；新版仅独立该调用通过）；完整正向签名会话、故障/断线实测、P4-A/B/C 真实组合隔离及独立签名复业均未运行。已完成的 Linux Lab 与 CI 回归直接复用，不重复拆分实验；现场单项不替代组合现场。
- 下一窗口须独立核 Git 准确源码、两端 22 source/manifest/launcher、信任/SSH pin 和现实 agent/主机 generation；重取 fresh R3 Protection、独立 scope 与 config/candidate（按原合同及另批窗口、快照/备份/Timer 授权），读取实际剩余窗口与各阶段时钟；旧 round 已结束禁止重放，既有快照/备份不可仅因停业或哈希相同自动当新鲜保护。
- 第一项仅完成固定入口完整 read-only preflight（签名 handshake/readiness/request/hello/ack/SSH exit、双锁、foundation、log anchor），记录实际总耗时与最长 guard，检查断线/超时/未知结果处置。失败保留原件；不重试已消耗阶段、不自动恢复或启动。当前 gate=false，witness/isolate/exit 必须拒绝，不能凭专项/CI 通过开启。
- 完整正向写/消耗会话仍需单独审阅、授权 gate 变更与实际组合验收：原 VM/Mac 双签/一次性审批，Clover 代际、Worker 排空、真实 Origin/Public 矩阵与标签日志；独立复业 review/exit、人工 Timer 恢复签名 ACK、catch-up 稳定读回、fresh 三 GET/端，完整 signed result/ack + SSH exit=0。全过程窗口预算满足原 hard cap 与准入下限，不能以 0.205s 代替。
- 保持 `LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`、G5 NOT RUN、正式 D4/Google Drive DB DEFERRED、PRODUCTION NO-GO；正式首装、业务部署及暂停研究状态不变。此次仅验收文档更新，不执行生产操作。

## 2026-12-31 旧轮次现场证据与 R4-P5-C 修正（历史记录）

以下系操作者现场回执，不是本轮源码工具重新执行的结果。此前 P4-C 以 PR #3143 / `bb4b972def098442911080d6420d25cd013da9a5` 为基线完成候选入口，随后 PR #3144 合并；原候选的真实现场状态更新如下：

| 验收 | 观测 |
| --- | --- |
| 两端 22 源码、launcher、配置、实际签名信任 | Mac CPython 3.14.10 / OpenSSH 8.1p1；VM CPython 3.10.12 / OpenSSH 8.9p1；source manifest `9b8feca3f185124f917e08f6d29f3d042d2e324a6656651a94999eecb21f162c`，launcher `8faf27ad06477862f421c7b346ef7eab1a44bc18a191c428fa3aeccb11c163c1`；两端独立签名正负验证、固定 host pin，prewindow source/trust、跨签名与错 signer 拒绝 PASS |
| VM R3 历史、固定 SSH/sudo | `FULL_R3_HISTORY_PASS` (0.064s)，`FIXED_SSH_SUDO_LAUNCHER_PASS`，`ABSENT_CONFIG_REJECTION_PASS`；VM prewindow 41.617s；Mac prewindow PASS |
| R3 Protection | 原轮次 `b3ed3797f1e6c933aa3d0a67`，fresh snapshot witness `ac4e59644efd8bfc894d0c3b3f04c85205bf664eaa40b1fcee9fcd0f3287fc6d`；batch `20261231_205906`，一次备份、本地原件/Config 与 Nginx 远端 2/2 回读、DB `DEFERRED_BY_OPERATOR`。Protection SHA `76503b8031bbe1dc88b78db9b54ae34141f5ee23d8e462b9a9e1e135488484f7`；scope `02f1ea94f45c667800b12098856ff09838aa96f6e4c5a8b0b4e2d730c5f87f4e`，原 config `bb5b7ae405ae098b06f9111f32717787337129bc4dad6e95fd610f59b0f20ec3` |
| 固定入口正向 preflight | 8.013s 停止，`R4 ENTRY STOP; PRESERVE ORIGINALS; NO RETRY OR START; OUTCOME MAY BE UNKNOWN`；随后 VM 只读逐段诊断 CONFIG / TRUSTED_SOURCE / PROTECTION_BINDING / VM_SIGNER / R3_HISTORY / ORIGINAL_LOCKS / FOUNDATION_INIT / LIVE_PROBE / FOUNDATION_CHECK PASS，`FAILED_STAGE LOG_ANCHOR` / `PerimeterRejected: untrusted Nginx log parent` |
| 独立 Timer 恢复 | 独立 observer + 操作者只 start 三 Timer 一次，前时钟 SHA `47bf6540caafda55a6db16b2db17cd133ec47cc5fa6be4514faa5cacdbb1bfc6`，后 SHA `30dbbe2c84a929867cf68ed9f1a0aa9394fbaf9988dc68ccfa86a4514a9160ea`，三个均 `NO_NEW_TRIGGER_OBSERVED`、`stableIdle=true`、`ORIGINAL_PERIMETER_UNCHANGED_PASS`、`INDEPENDENT_TIMER_RECOVERY_PASS`；`canExecute=false` / `restoreProven=false`，不是已签名隔离后的 exit 链，亦不证明没有漏跑 |
| 完整端到端 | 正向 preflight 未通过；witness/isolate/exit 签名链、真实组合 HTTP/Worker/Clover、全会话实测预算未验收；旧轮次结束，保留原材料，不重试或复用 |

现场只读元数据：`/var` root:root 0755；`/var/log` root:syslog (GID 111) 0775；`/var/log/nginx` root:adm (GID 4) 0755；`access.log` www-data (UID 33):adm 0640 regular；`getent group 111` 为 `syslog:x:111:`，`getent group 4` 为 `adm:x:4:syslog,ubuntu`，UID 33 为 www-data。原实现一律拒绝组可写父目录，故拒绝正常 Ubuntu 日志布局。禁止为通过预检 chmod/chown、改变用户/组、放宽任意父目录或修改 Nginx、logrotate、sudoers。

**P5-C 源码合同（已合并；专项现场验证通过）**：仅对精确 `/var/log` 的 root:syslog 0775 放行这一已审布局，正反 NSS 名称/GID、非 root syslog 账户、主组及显式/枚举的主组成员核对；其余目录仍拒绝组/其他写，日志仍为原 root/www-data UID、regular/单链接、非组/其他写。以固定路径逐级 `O_DIRECTORY|O_NOFOLLOW` + dir_fd 开启和保持整条目录 FD，逐级核 device/inode/uid/gid/mode 及当前链接；日志只读 no-follow/nonblocking。原保护 `LivePins` 的 systemd MainPID/InvocationID、bootId、master startTicks 和 root master 进程观测前后绑定；通过固定 `/proc/<master>/fd` 与有界 fdinfo 验证该 master 持有指向同 device/inode 的可写 O_APPEND FD；未关联、轮转、替换、权限或代际漂移均拒绝。原 offset/完整行/尾部摘要/16 MiB 上限、标签方法路径状态及唯一性、证据过期与 guard 继续适用。持久 prepared anchor 新增目录链、文件元数据与 writer generation 投影，不保存原始日志；这证明当前日志与受保护 Nginx master 的 inode 关联，不是对已被攻陷的 root/日志所有者或所有历史日志的密码学来源证明。

三个真实使用边界均从原保护传入同一个 fixed read-only runner 和 pins：VM preflight、admission 前、同进程 Origin/Public（含 current 重读）。未新增外层文件或改变 launcher 22 项名字、正式交付成员、正式 installer、sudoers、签名协议、HTTP 矩阵、授权/写入 gate。该修正已通过 PR #3145 / CI #8023 合并至 dev；实际 master FD、NSS 主组核对及新版只读 log_anchor 已专项现场验证（见上）。完整入口附加耗时仍须实测。

**下次窗口前置**：新版源码和不变的信任/SSH pins 已由两端审核布置，旧轮次原件已归档；真实新版 log_anchor 专项通过，完整正向 preflight 尚待。下一窗口必须独立核最新准确源码与现有信任材料、重新确认 operator/SSH agent 中既有身份有效（3600s 生命周期；不重建 key、不改 SSH），并以全新 round/scope/config 及 fresh R3 Protection 另获授权，按上节收口边界完成组合验收。

## 1. 固定边界

- `LIVE_MUTATION_ENABLED=False` 原代码不变；Mac 与 VM 的 witness / isolate / exit 在 gate 关闭时均拒绝；仅已授权的 read-only preflight / 历史 review 可以走认证路径，其中 review 仍需既有真实历史签名原件和 receipt。不得为测试在现场覆盖 gate。
- 不修改 `install_minimal_executor.py`、正式启动器、固定 5 Bootstrap / 17+Manifest Runtime / 9 helper / 3 drop-in / 32 Kit / 15 Mac 交付成员、sudoers、业务模块、DB、依赖或 CI 门禁。P4 使用独立外层源码，绝不调用 installer task、retain、start、stop-post、迁移或恢复。
- 原 Linux Lab D4-E/D5/D6/D7 与 D8 原始证据继续有效，覆盖单项原语，不代表新的完整 SSH/签名会话通过。G5 NOT RUN、正式 D4 DEFERRED、Google Drive DB 回读 DEFERRED、restoreProven=false、PRODUCTION NO-GO。

## 2. 固定现场材料合同（源/信任已现场布置，新轮次材料待授权）

两端先由操作者在已审阅的**最终远端 head/准确 commit**上独立核源码；随后才另批授权布置私有目录。不能使用当前未提交分支、可变 tag、用户可写 staging 或现役 Runtime 的 Python 作为 VM 提权执行来源。不要重新用 live 文件计算「可信」历史 pin。现有准确完成的 source manifest 与 launcher 见上；下一轮 config 尚未产生，不能构造假 scope 或使用旧 round。

| 对象 | Mac（本人 UID） | VM（root:root） |
| --- | --- | --- |
| 独立外层根 | `~/.sanq-perimeter-entry` | `/opt/sanq/perimeter-entry` |
| 已独立核 SHA 的启动器 | 根下 `sanq_outer_launch.py` | 同名固定路径 |
| 同一原 canonical 配置 | 根下 `config.json` | 同字节及独立审核来源 |
| 受信源码 | 根下 `source/ops/release`、`source/ops/runtime`，仅 launcher 的 `SOURCE_PATHS` 22 项 | 同一文件、SHA、目录成员；禁止额外文件、symlink、pycache |
| 轮次材料 | `round/scope.json`、`round/candidate-api.conf`、`round/candidate-web.conf`、原 `round/protection.json` | 同 scope/candidate；Protection 仍读原 R3 固定 /root 路径 |
| 公共签名信任 | `operator.allowed_signers`、`vm.allowed_signers` | 原 `/etc/sanq/perimeter-trust/mac-operator.allowed_signers`、`vm-witness.allowed_signers` |
| 签名器 | `operator-signing.pub`（独立 Ed25519 签名公钥，私钥仅在 Mac agent；不复用 VM key） | 固定 `/etc/sanq/perimeter-trust/vm-witness` root 私有 Ed25519 签名身份，独立授权配置 |
| 回执目录 | 根下 `receipts/` | 同名根私有，原 P2/companion root 路径不变 |

所有上述私有目录 0700；launcher、source、config、round、trust originals/signing 相关文件必须本人或 root、单链接、0400/0600（原 VM allowed-signers 要 0600），父目录非其他账号可写。Mac existing `~/.sanq-deploy/{target,known_hosts,identity}` 仍由原 transport 检测，不改变文件成员或 SSH identity。SSH known_hosts 固定单 Ed25519 alias；配置的 host key pin 是解码 SSH 公钥 blob 后 SHA256 的 64-hex，不是对 known_hosts 文本的 SHA。Mac 独立审阅该 pin 和 target host；VM 实际 /etc/ssh/ssh_host_ed25519_key.pub 只读对应验证。签名 allowed-signers 原件的 SHA 应在独立安全通道核准，单行 principal + ssh-ed25519 + base64 blob，原 namespace `sanq-runtime-perimeter-r4-v1`、principal `sanq-r4-operator` 与 `sanq-r4-vm-witness` 不变。实际公钥 blob 必须不同；Mac 不把私钥传 VM，VM 不用 SSH host key 做 witness。

配置为排序、紧凑 ASCII JSON 加末尾 LF，只有：

- `kind = sanq-r4-perimeter-entry-v1`
- `sourceCommit` = 已审核最终 commit 40-hex；`sourceFiles` = `SOURCE_PATHS` **精确集合**到各原始 bytes SHA256 的映射（不要从现场未知文件自证；用可信检出逐文件准确读回）
- `scopeSha256` = 原 Scope canonical digest；`candidateSha256` = api/web 两完整候选原始 bytes SHA
- `sshHostKeySha256`、`targetHost`、`operatorAllowedSignersSha256`、`vmAllowedSignersSha256` = 独立已核准原件 pin。

信任的起点是操作者对**启动器本身**及配置原件的独立核验和安全布置；启动器不能自证自身真实来源。两端配置 SHA 通过 VM signed readiness、Mac signed request、VM hello 相互绑定，witness bundle 的私有 context 记录阻止轮次中途更换入口配置。加载器在任何项目 import 前核目录精确成员和所有 SHA，项目模块由捕获的可信 bytes 编译并清理原只读 helper 改动的 sys.path，从不导入旧 Bootstrap 或 retained archive。历史 pins 直接取 R3 原源 SHA `822a09926cd800155302e67420839b6ef6ee94af780ef3352644caee065cd470`（本轮已按原文件完整字节重新核对），固定旧 Bootstrap 五件、F8/F9 旧 Retain 四件、原 incident 三件 SHA 和 device/inode、历史 failed manager/Exec 观测。不能因为 VM 重启、clone 或手工移动令 inode/InvocationID 不同就自动接受新 pin。真正历史迁移另行授权审阅；不适用于凭空创建的 lab clone。

## 3. 一次性会话说明

以下是后续**另批授权、材料完备后**的候选 Mac 入口，不是本轮可执行生产命令。Mac CPython 3.14.10 / VM CPython 3.10，使用 `-I -S -B`。沿用现有固定 SSH profile、agent 身份和 SSH options；唯一远端命令为固定路径 `sudo -k -S -p SANQ_R4_SUDO_PASSWORD: -- /usr/bin/python3 -I -S -B /opt/sanq/perimeter-entry/sanq_outer_launch.py vm`，无任意参数/远端 shell、无 NOPASSWD 变更、无 PTY/agent forwarding；操作者仅在本地 TTY 无回显输入一次 sudo 密码（仅通过固定 SSH stdin，非 argv/env/日志/回执；不保存密码，Python 进程内短暂处理）。VM signed readiness 返回后才发送首个协议 frame，避免 sudo 读取业务协议数据。错误密码、额外诊断、无 prompt、错 host pin、错签、超时均停止，不自动重试。Mac Catalina/OpenSSH 8.1 已实际验证 -Y sign/verify、错误 signer 拒绝和固定 sudo transport；完整签名 pipe 正向会话仍待实测。

```bash
# 只读预验收（仍需批准访问 VM 和实际源/信任材料布置）
python3 -I -S -B "$HOME/.sanq-perimeter-entry/sanq_outer_launch.py" mac preflight
# 下面三类写/消耗会话在本版本 gate=false 时必拒绝，不能用于现场。
# 将来另行审阅批准 live gate 后才可逐步执行：
# python3 -I -S -B "$HOME/.sanq-perimeter-entry/sanq_outer_launch.py" mac witness
# python3 -I -S -B "$HOME/.sanq-perimeter-entry/sanq_outer_launch.py" mac isolate
# python3 -I -S -B "$HOME/.sanq-perimeter-entry/sanq_outer_launch.py" mac review
# python3 -I -S -B "$HOME/.sanq-perimeter-entry/sanq_outer_launch.py" mac exit
```

1. preflight 真签名 handshake、准确 source/配置、R3 历史 pin、原双锁、现役基础、log 目录链/文件/受保护 master FD 代际与原候选环境；仅正常只读保护状态，不能推导 START。
2. witness: Mac 输出已消耗 intent 原件；VM 在原双锁下独立读取 R3、历史 guard、完整 witness 及最小 evidence；两端各自 create-only 保存原件、签名、入口配置 SHA。收到或落盘失败不生成新 witness。
3. isolate: 显示 scope / source / candidate / 两签名原件摘要及有效期，用户独立输入指定 nonce 确认；审批、原 admission、外围状态机和 P4-A/B 持久回执依次；签名 public 交换复用同 SSH 会话，结果及最终 SSH exit=0 才显示完成。隔离 grant 的过期点取 Mac/VM/approval 三者最早值。
4. review: 用历史有效时点签名核原 isolate admission，锁内独立重新观察，不获新写入权。保存实际 VM 签名 review；UNKNOWN 阻断 exit，不能重签旧 approval 或自动刷新 review。
5. exit: 独立新 nonce、原 review digest 和原 isolate approval；同进程 P4-A Clover 新代际、P4-B Worker 排空及反向恢复；先得到 perimeter-restored，尚不复业。另发签名 timer-review（scope/approval/nonce、restored receipt SHA、暂停时钟 SHA、固定三个 timer）。操作者单独确认后，双方持久记录并由 VM 签名 ACK；此时才在第二个已认证 terminal **人工**运行固定 `sudo /usr/bin/systemctl start sanq-backup.timer apt-daily.timer apt-daily-upgrade.timer`（以源码 TIMERS 顺序为准）。入口绝不调用 timer start、enable/disable 或 service start。等全部 waiting/idle/success、无排队、前后 trigger/service start+exit 时钟配对和连续 ≥5 秒相同稳定观测；若有新配对，记录 CATCH_UP_EXECUTION_OBSERVED；无新触发只记录 NO_NEW_TRIGGER_OBSERVED，不声称没有漏跑。Timer 恢复超时、未匹配、失败、误操作、断线：保留现状和已消耗原件，禁止自动重发。之后才执行独立三 GET/端的业务验收。
6. 最终 result 的签名绑定当次 VM/Mac nonce、scope、配置、动作；Mac 回签收到，VM 正常退出，Mac 检查 SSH exit 和无尾部数据。所有状态保留 false 的 START/restore 位。

## 4. 生命周期与预算

- Mac/VM launcher 全会话 1800s 单次 wall cap；Mac SSH 进程独立组，握手 prompt 最多 60s；本地签名/验签各 15s；VM launcher 持有子进程组，在 pipe HUP/ERR 或 hard deadline 时 TERM/KILL，Mac finally 关闭 stdin 并终止原 SSH 进程组。阶段 grant 最早绝对过期绑定进一步缩短本进程 alarm，禁止续期。
- 候选准入下限 isolate 1440s，exit 1200s（含人工确认、原 guards 和完整 HTTP；独立 timer catch-up 上限 300s，public challenge 自身仍最多 600s；Mac 等 challenge 和 challenge 内实际探针预算分开），不足则在 admission 前拒绝。本轮为保守初始预算，不是现场实测承诺。真正 Nginx/Docker/systemd 已接受的操作可能继续，杀 CLI 不表示撤销；保留 PENDING/UNKNOWN，不自动恢复、不重放。
- timer 中间部分 active 仅由专门的只读 observer 等待，不把过渡状态当成基础 guard 成功；最终再交回原真正 R3 foundation/业务证据。整个过程仍持原双锁。

## 5. 验收矩阵（分开记录，不将 CI 当现场）

| 验收 | 证据要求 | 当前 |
| --- | --- | --- |
| 固定 source/原件/错 pin | 22 精确文件、配置/签名/host 原件、错 file/symlink/额外 import 拒绝 | P5-C 与 P6-A 双端原 source/manifest/launcher/trust/host pin PASS；P6-A 新 helper 精确 SHA、precheck、同一 Scope/Config PASS；该轮已结束保留私有材料，不重放 |
| 两端真 signer / 固定 sudo / 端到端 pipe | Mac Catalina 实际 CPython/OpenSSH、VM Jammy，同一已核 source、正负签名、错误 sudo 一次、原 profile pin | 原实际双签/反例与固定 SSH/profile/identity/sudo PASS；P6-A 完整正向 read-only signed pipe FIELD_VERIFIED、SSH exit 0；写操作及签名 exit 组合 NOT RUN |
| 历史归档/Bootstrap | 原 3 archive bytes+device/inode、5 old bootstrap、4 retained、failed manager exact | P4-C 实际 FULL_R3_HISTORY_PASS；P6-A precheck、R3 Protection / 独立 recovery 原历史与双锁复核 PASS |
| P4-A/B/C 组合 | CI 聚焦合成链真实 core journal / Clover companion / WorkerDrain / VMExchange；全量 ops-checks 与 Py3.10，实际 Lab 既有单项证据复用 | P4-C CI 全绿（据操作者）；P5-C PR #3145 / CI #8023、P6-A PR #3147 / CI #8027 SUCCESS，真实隔离/复业组合 NOT RUN |
| 日志可信路径及 writer | Jammy root:syslog 0775 仅精确路径例外；no-follow dir_fd 链、单链接 regular log、原 inode/master 可写追加 FD、代际/路径漂移及轮转拒绝 | P5-C LOG_ANCHOR FIELD_VERIFIED（真实调用，专项 0.205s）；P6-A 完整正向 preflight FIELD_VERIFIED |
| 超时、断线、进程 | 在非生产系统做 witness/隔离/公探针中断、SSH HUP、Mac/VM kill、超时、子进程退出，保留 intent/未知、不自动重播；记录各阶段 wall time、最长 guards | 旧 P4-C 8.013s fail-closed；P6-A 完整正向 wall 12.405s、exit 0，非逐 guard 时长；P6-B 非生产真实 POSIX 14 场景及 real signed SSH 9/9 已通过，连续合法帧风险待 P6-C 授权修复；实际 Mac/VM guard 时钟、写入签名组合待验 |
| Timer 独立恢复 | 无 signed ACK 不提示执行；过早恢复拒绝；部分恢复、service failure、排队、catch-up 完整时钟、超时拒绝；成功仅可在人工恢复后 fresh business | P6-A 独立 observer 恢复 FIELD_VERIFIED，三个 NO_NEW_TRIGGER_OBSERVED、stableIdle、原外围不变；不是 signed exit/无漏跑证明，签名 exit 组合 NOT RUN |
| 完整现场 | 新鲜准确 R3 Protection、原双锁、正确候选、原 generation、Origin/Public 32/32 + HTTP/loopback/log tag；独立 exit 与三 GET/端、真实 Timer catch-up、原环境读回 | P6-A fresh Protection / 完整正向只读 preflight / 独立 Timer recovery FIELD_VERIFIED；真实隔离/复业组合 NOT RUN；PRODUCTION NO-GO |

R4-P6-A 已完成真实正向只读会话、签名 pipe 及实际 wall 耗时，并独立恢复 Timer；已结束本轮，不重放或自动腾空私有材料。完整隔离与独立复业仍需另批正式授权、重新核验实际信任/现实状态、新 Protection 与对应材料，以及其自身准入和故障验证。不得凭本轮 FIELD_VERIFIED 或 CI 全绿翻转 gate、宣布完整 R4/P4-A/B/C 组合或正式首装完成。若后续有阻断，集中在对应入口修复，不重复拆分 D1-D8。
