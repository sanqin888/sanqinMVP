# FI-MAC-1B8 — 受限 CloudShell 人工见证的离线合同与剩余执行门禁（2026-12-05）

> **状态：USER_APPROVED_BOUNDED_MANUAL_WITNESS_DIRECTION / OFFLINE_MODEL_AUTHORED / CI_UNVERIFIED_AT_AUTHORING / NO_LIVE_SUBMIT / PRODUCTION_NO-GO。** 用户明确授权方案 B 的受限人工见证路线，以及本地合同/离线测试实现。本批不授权创建 AWS 快照、修改 IAM/sudoers/cloud-init、发送真实 SSH 安装回复或首次安装。

## 1. 有意改变的信任层级

此前来源假设是：Mac 在独立受审 AWS 会话中调用 API，自动验证 STS / Lightsail 响应与当前 VM challenge。当前旧 Mac 不安装新版 AWS CLI，用户改选 **AWS Console → CloudShell / IAM `sanq-operator` + MFA 人工查看**。

用户明确接受未来以**审计充分且严格限域的人工见证**替代原 **程序直接认证 AWS 来源**作为其中一个准入条件；这改变安全来源权威。它有剩余风险：操作者可能看错账号、快照/实例、时间；截图/复制的 JSON/hash 没有数字签名、不能证明 CloudShell 输出未被替换；MFA 声明不是程序可独立验证的事实。**不能把人工见证再称为 `awsOriginAuthenticated=true`**。后续 live 接线应使用**明确命名的不同人工授权门**，不得复用旧布尔字段假冒 API 来源。

**边界：** 这次只批准本地设计/纯离线验证器。真正用该人工来源让生产 VM 执行安装，仍需独立完成一次生产维护窗口、现场 sudoers、G3 密码 sudo、安装介质不可替换、正确快照、二阶段限时人工批准/离机记录、fail-closed UNKNOWN 处理和公开提交入口的安全实现及验证。不能因为一份离线包字段齐全就自动将 `readyToInstall`、`canExecute` 或 `installationComplete` 变为 true。

## 2. 已完成的现实只读取证

用户实际使用 `sanq-operator` IAM 用户、MFA 登录及 CloudShell，并报告 STS 和 `ca-central-1` 的 `GetInstances`、`GetInstance`、`GetInstanceSnapshot` 查询成功：

- 生产 `Sanq-AWS` 的唯一系统盘 `/dev/sda1` 为 60 GiB，另可读取实验机 `SanQ-G3-LAB-20261205`；
- 历史手动快照 `Sanq-AWS-1795323254` 是 `available`、`fromInstanceName=Sanq-AWS`、`isFromAutoSnapshot=false`、60 GiB、`createdAt=2026-11-22T04:54:23.693000+00:00`。

**仅代表只读权限/历史快照存在**；历史快照不符合以后 VM 第二帧的全新 `sanq-runtime-<challenge>`，也不证明当前生产数据一致性或可恢复。

## 3. 本批代码及不变量

新增 `ops/release/sanq_install_manual_witness.py`，不改原 `sanq_install_peer.py`、`sanq_install_evidence.py`、`install_minimal_executor.py` 或 `sanq-install.sh`。使用原 `frames.Review` 二阶段原件及 FI-MAC-1B6 的 `sanq_install_aws_metadata.compare_metadata`，只接受严格 canonical JSON 人工见证包（最大 16 KiB）与三份**无签名** AWS JSON（由原模块限制每份最大 256 KiB），必须满足：

1. 精确 `sourceSha / retentionId / installationId / challenge / targetInputSha256`，以及 `intent/writers/archive/receiptSha256`；预期账号、Region、实例 ARN/name 和 `sanq-runtime-<challenge>` 的快照 ARN/name；
2. STS 响应声称是同账号 `arn:aws:iam::<account>:user/sanq-operator`，与人工包中明确身份一致；不接受 Root、其它 IAM 用户、STS role 或跨账号。此处**只是字段一致性**，并非验证 MFA/TLS/签名；
3. 三份原始 JSON 的 SHA-256 与人工包精确一致；原 crosscheck 必须核相同实例/系统盘、非自动快照、`available`、挑战之后创建和所声称的观察时间；
4. 人工声明必须分别是布尔 `true`：已通过 AWS Console 看见本会话、CloudShell、MFA、准确快照、未导出 AWS 凭据，并确认**单个批准维护窗口**；窗口只接受 `YYYY-MM-DDTHH:MM:SS.ffffffZ`，开始 ≤ challenge < 人工观察 ≤ 窗口结束，长度不得超过 1 小时。所有时间都只是声明，不是可信时钟证明；
5. 拒绝多字段、缺字段、重复键、NaN、冒用旧快照、自动快照、错误系统盘、错误来源及时间；**本内存审核对象只允许一次成功检查，失败同时冻结它和本轮 Review**。这是内存内的一次性检查，**不能替代 VM 已有持久单事务/双锁和离机耐久防重机制**。

输出只包括本轮固定身份、快照 ARN、原始字节摘要和 `MANUAL_WITNESS_CLAIM_STRUCTURALLY_REVIEWED`。其中 `manualWitnessClaimStructurallyMatched=true` **不代表正式人为审批已经外部核实**；`awsOriginAuthenticated/operatorSessionAuthenticated/manualAttestationAuthorizedForProduction/snapshotAvailable/offHostRetentionConfirmed/readyToInstall/canExecute/installationComplete/restoreProven/remoteOperationPerformed` 始终为 `false`。没有生成 VM evidence reply、离机 ACK、AWS 快照、SSH 提交或 sudoers 配置。

新增 `ops/release/tests/test_sanq_deploy_install_manual_witness.py`：本地离线正负夹具检查精确绑定、旧历史快照拒绝、MFA/窗口/账号声明、STS Root/其它身份拒绝、长度/重复键/NaN、未知参数、二次使用与断裂冻结，以及未接入生产 live/public CLI。MCP-workspace 不能执行测试，后续提交远端前须经用户审阅，GitHub Actions 执行实际 Python 3.14/3.10 回归。

## 4. 后续真实执行之前的单独任务

- **人工见证准入 / 操作者权限收口：** 需要完整人工签署/确认的维护窗口信息，区分`operatorWitnessClaim`、获批准的`manualAdmissionDecision`、二者的有效期和唯一身份，保存到已审、不可覆盖、Mac 离机材料中。仅声称 MFA=true 的数据不得被独立自动权限放行。
- **特权调用独立审批：** `sanq-install.sh submit` 当前未开放；既有私有 `sanq_install_peer` 接入真实 `LiveChannel` 会推进 root 安装。必须审核所有传输和故障路径、仅准确单次 sudoers allowlist 以及 G3 密码 sudo 生产切换，不能用当前模型伪造 `authenticatedAwsSession=true` 绕过旧 VM 合同。
- **云快照创建人分离：** 只读 IAM `sanq-operator` 没有获得快照创建权；需要未来另批有界人工快照创建权限及维护时间批准。快照必须于本轮 challenge 后创建，确认写入冻结/恢复目标和 `available`，失败停止，不拿旧生产/G3 快照顶替。
- **真实灾难处理：** 中断/失联/非零返回/UNKNOWN 保留单事务事实和故障冻结；禁止重交、停止未知 systemd 任务、清 marker、在未核恢复点前自行解冻。恢复计划须同时考虑快照之后的会员/订单/支付/账务。
- **独立主动验证：** 隔离环境离线/真机只读，再生产专批，验证离机索引 create-only、fsync/readback、root 历史证明、CloudShell 操作者真实身份/区域/本次快照。

## 5. G3 实验资源保留和未来清理建议（当前不删除）

仓库 [G3 A+D AWS 回执](Runtime-G3-A加D方案决议与AWS连续重初始化回执-20261205.md) 已登记 `SanQ-G3-LAB-20261205`、`SanQ-G3-BASE-20261205` 和 `SanQ-G3-SUDO-READY-20261205` 两份 `available` 快照。G3 连续 clean 幂等 PASS，CA 文本追加风险有限接受，跨实例相同候选 SHA 单项获明确 WAIVED；然而生产 G3/G4/G5 门禁尚未完成，而且 G3 实验机**没有**可用于正式 Runtime `<plan-id>` 的业务安装材料。

**建议暂不删除**，至少先审 G4 及即将进行的生产 sudo 切换是否仍要用此机做身份/hostkey/备份回归；保留两份快照直到能确认 BASE 原初恢复和 SUDO-READY 候选恢复用途均不再需要。后来若用户优先节约 Lightsail 费用，可以在保存原始 G3 审计包及必要回退快照、确认无关联任务/网络或密钥需求，并另行明确授权后删除测试机及无用快照；**停止测试机通常不终止实例账单**。AWS 官方说明删除实例会清理关联自动快照，而独立手动快照仍需单独管理、继续收费。生产旧手动快照 `Sanq-AWS-1795323254` 与 G3 不同，**绝不能随测试机一起删除**；生产恢复点替换需另审最新业务备份/恢复证明。

官方参考：[Lightsail 删除实例注意事项](https://docs.aws.amazon.com/lightsail/latest/userguide/delete-an-amazon-lightsail-instance.html)、[Lightsail 手动/自动快照及费用](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-faq-snapshots.html)。

**当前结论：** 本地实现与记录待审，PR/CI/生产准入都未完成，首装保持 NO-GO。
