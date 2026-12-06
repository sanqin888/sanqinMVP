# Runtime FI-MAC-1B9 — 人工批准原件、VM 快照协议兼容与有限等待窗口审计（2026-12-05）

> **状态：DESIGN_ONLY / PR_3092_CI_7889_SUCCESS_MERGED_DEV_9d9d8b45 / BOUNDED_MANUAL_ATTESTATION_DIRECTION_APPROVED / LIVE_VM_PROTOCOL_CHANGE_NOT_AUTHORIZED / PUBLIC_SUBMIT_DISABLED / PRODUCTION_NO-GO。** 本批仅梳理原有受限安装协议与 FI-MAC-1B8 纯离线审核之间的差异，未改源码、AWS/SSH/sudoers、生产 VM 或客户端公开入口。

## 0. 1B9B 实施续记（2026-12-05，本地待审）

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
