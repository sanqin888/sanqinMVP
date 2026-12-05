# Runtime FI-MAC-1B6 — AWS 元数据离线交叉核查合同（2026-12-05）

> **状态：PR_3091_CI_7887_SUCCESS / MERGED_DEV_f9f2a03c / AWS_ORIGIN_NOT_AUTHENTICATED / NO_AWS_SESSION / PUBLIC_SUBMIT_DISABLED / PRODUCTION_NO-GO。** 此文只定义受限的开发与离线审阅模型，不提供可执行的 AWS / SSH / root 安装命令，不授权生产首次安装。

## 1. 为什么仍需要这一阶段

2026-12-05 PR #3090 经 CI #7884 SUCCESS 合并 `dev@ce185c1a`。现有 `sanq_install_peer.observe_one_session` 能对 VM 三帧请求、Mac 原始目标、人工快照材料和离机索引做有界且同代次的检查，但快照回执中的 `authenticatedAwsSession: true` **仍是输入方声称**，并非 Mac 独立执行 AWS 认证查询的证据。仅因为 JSON 中的 ARN、名称、时间、状态正确，就放行 `installation-submit` 会突破现有安全合同。

AWS 官方接口包含本批需要的字段：

- [STS GetCallerIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html)：`Account`、`Arn`、`UserId`。
- [Lightsail GetInstance](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetInstance.html)：`instance.arn/name/location/hardware.disks`。
- [Lightsail GetInstanceSnapshot](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetInstanceSnapshot.html)：`instanceSnapshot.arn/name/createdAt/state/fromInstanceArn/fromInstanceName/isFromAutoSnapshot/location/sizeInGb` 等。

这三种**原始返回值**如果仅从任意文件/剪贴板输入，本身没有签名或来源真实性，**不能**因为写着 `Account` 或 `state: available` 就断言真正从认证 AWS 会话读取。STS 响应文本也能被伪造。

## 2. 本批实现（仅原 Ops/Runtime 私有模块）

新增 `ops/release/sanq_install_aws_metadata.py::compare_metadata`，输入：

- 原 `frames.Review` 在第二帧（已获取本次 `installationId`、`challenge`、`expectedTarget`、`challengePreparedAt`）之后的内存状态；
- 三段来自**待独立确认来源**的 `sts/get-instance/get-instance-snapshot` 原始 JSON 字节；
- 独立操作者声称的 `observed_at` UTC 时间（仍不是可信时钟证明）。

只进行无副作用的受限字段比较：

1. 三段输入 256 KiB 上限、严格 JSON 对象、无重复键/NaN；原值不回显；
2. STS `Account` 与原目标 12 位账号一致，`Arn` 同账号、`UserId` 非空，**不表明响应已认证**；
3. 实例 ARN/name、region/availability zone、唯一 attached system disk 的路径和大小与 VM 原目标一致；
4. 快照名称精确为 `sanq-runtime-<challenge>`，ARN 属于同账号同 region 的 Lightsail InstanceSnapshot，非自动快照，目标实例 ARN/name 一致，`state=available`、无外接磁盘、快照大小和位置合格；
5. 按输入时间要求 `challengePreparedAt < createdAt <= observed_at`，这些时间均是未认证输入，不能升级为可信时序证明。

返回状态只能为 `CLAIMED_AWS_METADATA_STRUCTURALLY_MATCHED`，并含三个输入的 SHA-256 以供离线比对，但：

`awsOriginAuthenticated=false`、`operatorSessionAuthenticated=false`、`snapshotAvailable=false`、`offHostRetentionConfirmed=false`、`readyToInstall=false`、`installationComplete=false`、`canExecute=false`、`restoreProven=false`。

新增 `ops/release/tests/test_sanq_deploy_install_aws_metadata.py` 离线夹具，测试账号/角色错配、实例/系统盘/快照篡改、超前或无效时间、重复字段、NaN、超限输入、错误事务阶段及**没有公共 submit/真实 AWS 接线**。

## 3. 将来真正证明 AWS 来源需要什么

**本批不建立第二个 AWS 来源权威，也不将已有假声明改成已认证。** 下一批 FI-MAC-1B7 应在现有 `ops/release` 审阅过的操作者边界里设计**实际 AWS 认证会话来源**：明确由已认证的 AWS CLI/SDK/CloudShell/TLS 会话即时读取并将身份及响应与本次随机 challenge 固定绑定，拒绝任意 JSON 文件充当 AWS 源；明确 IAM 最小只读权限、凭据生命周期/不写仓库/不发给 VM、来源无法认证时如何阻断或保持冻结，以及 SDK/CLI 依赖是否改变当前 Mac 运行合同。

**需单独审核并批准的边界**：若将外部 AWS API、凭据/会话管理或现有公开 `sanq-install.sh submit` 接线加入 Mac 客户端，这将改变现有外部系统访问/执行权限边界。必须先说明技术来源、依赖、失败模式、替代方案、审计与人工许可，再授权实施；不能靠这份离线审阅文件绕过这一关。

将来真实人工快照操作必须在**已获另行授权的维护窗口**执行，按 VM 同一代次生成 challenge 后才可创建、检查快照。AWS 对象 `state=available` 不代替来源证据、disk 实际内容恢复验证或完整业务健康验收。与现有 `offhost.retain_index` 的 fsync/readback 及 root 最终原件查询仍保持分开的独立门禁。

## 4. 兼容、测试及完成判据

- 所有者仍是 `ops/release`，Python 标准库实现，无 AWS CLI、boto3/SDK、网络调用、SSH、sudo、数据库、Compose、systemd、C1、PWA/POS 或持久状态新增。17+Manifest、九个 Helper、原双锁和 12-context 架构基线不变。
- 该实现经 [PR #3091](https://github.com/sanqin888/sanqinMVP/pull/3091) [CI #7887](https://github.com/sanqin888/sanqinMVP/actions/runs/47565801943) 最终 SUCCESS、squash 合并 `dev@f9f2a03c`；Mac 3.14.10、Python 3.10、默认 Release 和 C1 回归均成功。这证明源码离线测试通过，不证明 AWS 真实会话或 VM 安装。
- 本阶段可声明 **离线 AWS 元数据字段交叉核查源码已编写**，不可声明 AWS 来源真实性、生产快照可用、正式首装可执行、G5 E2E 已通过或 Runtime ready。生产维持 **NO-GO**。
