# Runtime FI-MAC-1B7 — AWS 认证来源与首次安装操作者权限方案评审（2026-12-05）

## 2026-12-05 — FI-MAC-1B8 已获受限人工见证方向授权（本地离线候选）

用户已明确授权在保留 B 方案的情况下，**设计并实现受限人工见证合同和离线测试**。同一 Runtime/Ops owner 新增 `sanq_install_manual_witness.py` 的严格输入审查，只接受与本轮 VM challenge、来源及单独维护窗口绑定的人工声明和三份无签名 AWS JSON；程序仅确认结构匹配，**不产生安装准入令牌、不将 `awsOriginAuthenticated` 改为 true、不调用 `sanq_install_peer` 或真实 sudo/SSH/AWS**。该授权承认未来以人工见证替代程序认证的风险方向，但**不包含生产 VM 执行、快照创建或 IAM 提权**。详细合同、负向测试、尚需的真实人工审批链和 G3 实验资源保留建议见 [FI-MAC-1B8 离线合同](Runtime-FI-MAC-1B8-受限人工见证离线合同-20261205.md)。当前保持 PRODUCTION NO-GO。

## 2026-12-05 — FI-MAC-1B8：方案 B 真实只读取证及人工准入待审

**IAM_CLOUDSHELL_READ_ONLY_OBSERVATION_PASS / MANUAL_ATTESTATION_AUTHORITY_NOT_APPROVED / LIVE_SUBMIT_NO-GO。** 由用户在独立 `sanq-operator` IAM 控制台登录、MFA 验证成功后，从网页版 CloudShell 提供的原始命令返回和截图形成下述**操作者报告**。本仓库工具未持有该会话、未独立验证其 TLS/AWS 响应来源；如需作自动化来源认证，证据层级仍不同。

| 取证项 | 用户提供的结果 | 本次可归纳的结论 |
| --- | --- | --- |
| AWS 身份/入口 | `sanq-operator` IAM 成功登录、MFA 二次验证，CloudShell `aws sts get-caller-identity` 正常返回 | Console/STS 人工观察 PASS；没有把 IAM 访问密钥发送到 Mac/VM |
| Lightsail 实例列表 | `ca-central-1` 的 `Sanq-AWS`、`SanQ-G3-LAB-20261205` 均能列出 | 该身份具备该区域的实际实例查询能力 |
| 生产实例磁盘 | `Sanq-AWS`；`/dev/sda1`、60 GiB、`isSystemDisk=true` | `GetInstance` 读取 PASS；不代表运行中数据或快照内容已验证 |
| 手动历史快照 | `Sanq-AWS-1795323254`：`available`、`fromInstanceName=Sanq-AWS`、`isFromAutoSnapshot=false`、60 GiB、`createdAt=2026-11-22T04:54:23.693000+00:00` | `GetInstanceSnapshot` 实际只读权限 PASS，**不是本轮随机 challenge 后的新快照** |

**严格不据此推出**：生产最新业务可恢复、PG/WAL 一致性、历史快照内容完整、精确新快照创建权限、权限最小性经过 IAM 实体策略全文审计、`awsOriginAuthenticated`、`restoreProven`、`readyToInstall` 或一次性授权生效。该 IAM 用户既有 `AWSCloudShellFullAccess`（组继承）、`IAMUserChangePassword`（用户直接）及 `SanQLightsailReadOnlyAudit`（用户直接），已见实际只读查询 PASS，但未审计自定义策略的完整版本及 IAM 有效边界。生产 Root 用户不应成为日常 CloudShell 取证身份。

### 实现前需人工决议的信任合同（不是用户已批准的变更）

1. **来源认证层级选择**：方案 B 的“实际经人眼在已登录 CloudShell 观察”是独立于现有程序 AWS 认证的**人为见证**；其导出的 JSON、截图、SHA 仍是可复制/可修改的无签名材料。若要允许其触发首次安装，就必须定义一个**明确、单维护窗口、单次 source/retention/challenge/快照 ARN 绑定**的人工批准例外及允许的残余风险，并由用户明确授权。不能将 `compare_metadata` 的结构 PASS 解释成 `awsOriginAuthenticated=true`，更不能伪造声明。
2. **精确权限与人机分工**：只读 `sanq-operator` 无自动 `CreateInstanceSnapshot` 权限。新快照由另一经批准的管理会话**人工**创建，不将生产 AWS Root 凭据注入 Mac、VM 或代码，也不因当前账户有 Root 就默认接受 Root 长期操作。先审新快照前的业务停写、一致性点、手动创建权限及维护窗口。
3. **三帧交互安全**：VM 第二帧真实 `challenge` 出来之前，禁止挑选旧快照/“最新快照”冒充新证据。即使人工同意，`sanq_install_peer` 真正写入 SSH 回复也会推进 root 安装；未来 live `submit`、暂时 sudoers、Mac 离机 fsync ACK、VM 两锁/失败冻结、历史终态查询分别需要生产级审阅及明确写入授权。没有结论时保持旧的 fail-closed，不重试、不重连、不重提、不自动解冻。
4. **清晰的实施替代方案**：最低风险是**仅记人工取证，不在 B 下首装**，直到将来方案 A 完成程序级 AWS 来源认证；另一选择是正式接受受限人工证明替代、补充独立审核字段/审计/拒绝测试和灾难响应，再由用户批准。两者不能同时宣称“保持原认证保证”和“用复制数据自动通关”。
5. **后续验收顺序**：G3 生产 sudo 切换及源文件不可替换 → 现场可恢复/日常备份和准确维护窗口 → 审查生产 IAM 手动快照创建权限 → 正式人工准入决议 → public `submit` 的安全活连接实现和测试 → 真实 Mac/VM/CloudShell 一次维护窗口验收与可复核 root 原件。每一步未过都不能提交真实任务。

**本次 FI-MAC-1B8 只读测试结果不构成方案 B 的人工证据代替程序认证授权。** 本地只补本文档和合同，不修改 Runtime/SSH/sudoers/IAM 权限或生产服务器。

## 2026-12-05 — 用户决议：当前采用 B，A 延后到更换开发电脑之后

**DECISION_B_MANUAL_CLOUDSHELL / A_DEFERRED_UNTIL_NEW_WORKSTATION / NO_LOCAL_AWS_CLI / NO_AWS_ADAPTER / PUBLIC_SUBMIT_DISABLED / PRODUCTION_NO-GO。** 用户明确选择**以现有条件作最少改动**：当前 Mac 继续通过既有 Python 3.14 + 受信 SSH 操作；遇到首次安装/Runtime 维护需要 AWS 来源或快照信息审阅时，由操作者登录官方 AWS Console、在网页版 CloudShell 使用预认证 AWS CLI **人工只读查询与核对**。目前不对 Mac 安装 AWS CLI/SDK，不开发可信 AWS 自动协调程序，不增加 IAM 自动化凭据，不连接公开 `submit`；更换支持新版 CLI 的开发电脑后，**再单独审议**是否实施方案 A，而不是自动启动该阶段。

**范围严格限定为取证工作方式的选择，不是放宽原安装合同。** 用户这次没有批准把截图/复制 JSON/人工勾选当作与同一进程即时认证 AWS API 相等的来源证明，也没有批准对 VM 提交首装、创建/恢复快照、修改 sudoers、清除冻结或执行其他生产写入。凡原合同要求 `awsOriginAuthenticated=true` 或受信执行链而 B 仅具备人工见证时，**保持 BLOCKED / NO-GO**；如以后要采用“人工见证即可放行”替代程序认证，必须先单独给出风险、责任、可审证据和失败恢复方案，并取得明确授权。

### B 路线：未来获准维护窗口内的最小只读取证清单（当前不执行）

1. 打开官方 AWS Management Console → CloudShell；核对账号身份、角色与 Region，不在 Mac/仓库/VM 复制 AWS access key、session token 或使用 `aws configure` 持久保存密钥。CloudShell 沿控制台认证，但**结果复制到本机后丧失独立来源证明**。
2. 在 CloudShell 用三条固定**只读** AWS CLI 查询，并按当次**已审阅**的账号、Region、实例名称和确切快照名称替换示意占位符。CloudShell 的 `--region` 必须显式填写，不依赖当前 Console 选中区域。不得改用列表最新快照或拼接通配符：
   ```sh
   aws sts get-caller-identity --output json
   aws lightsail get-instance --instance-name "<已审实例名称>" --region "<已审Region>" --output json
   aws lightsail get-instance-snapshot --instance-snapshot-name "<本轮确切challenge快照名称>" --region "<已审Region>" --output json
   ```
3. **操作阶段必须准确：** 首次安装尚未取得 VM 第二帧 challenge 时，第三条命令没有合法的本轮快照名称，**只能做账号与实例预核**，不得猜造快照名或使用旧快照充数。取得真实同代次 challenge 且已获独立快照创建授权后，再人工核对 `sanq-runtime-<challenge>` 的来源实例 ARN/Region、非自动快照、系统盘覆盖和 `state=available`，以及本轮要求的创建/观察时序。**这份只读清单没有创建快照的命令。**
4. 在现有受保护的 Mac 本机离机目录登记会话的人工观察摘要、准确快照 ARN/名称、对照的安装 ID 与 challenge、核对时间及操作者批准状态；任何截图/文本对外分享先脱敏。不得把 CloudShell 的长期存储或生产 VM 当作该离机备份的唯一位置，也不得记录凭据和令牌。
5. 任一账号/Region/实例/快照/系统盘不一致、权限不足、`pending`/缺失或认证会话断开，记录 **BLOCKED / UNKNOWN**，停止本轮取证；不能自动重复提交首装、继续冻结后更新、清 marker 或恢复营业。与 `sanq_install_aws_metadata.compare_metadata` 交叉匹配最多只能标 `CLAIMED_AWS_METADATA_STRUCTURALLY_MATCHED`，其中 `awsOriginAuthenticated=false`、`readyToInstall=false`、`canExecute=false` 必须不变。

官方依据：[AWS CloudShell CLI 预认证](https://docs.aws.amazon.com/cloudshell/latest/userguide/working-with-aws-cli.html)、[STS get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)、[Lightsail get-instance](https://docs.aws.amazon.com/cli/latest/reference/lightsail/get-instance.html)、[Lightsail get-instance-snapshot](https://docs.aws.amazon.com/cli/latest/reference/lightsail/get-instance-snapshot.html)。

> **状态：DESIGN_REVIEW_ONLY / PR_3091_CI_7887_SUCCESS_MERGED_DEV / AWS_AUTHENTICATED_ADAPTER_NOT_IMPLEMENTED / PUBLIC_SUBMIT_DISABLED / PRODUCTION_FIRST_INSTALL_NO-GO。** 本文件是基于仓库现有实现与 AWS 官方文档的方案审计；未在 Mac、CloudShell、AWS 或 VM 上执行 API、命令、快照和安装。用户已批准开始下一阶段，但**尚未另行批准新增实际 AWS API 访问、凭据管理、安装公开入口或生产授权**。

## 一、上一阶段真实基线及漏洞性质

- [PR #3091](https://github.com/sanqin888/sanqinMVP/pull/3091) 最终 HEAD `afe5fdd9` 经 [CI #7887](https://github.com/sanqin888/sanqinMVP/actions/runs/47565801943) **SUCCESS**，squash 合并 `dev@f9f2a03cd5b745de084b815b5897a3eb43ad8fb9`。
- `sanq_install_aws_metadata.compare_metadata` 只读取**任意来源的三份 JSON 字节**并与 VM 第二帧 `Review` 的 challenge / account / instance / snapshot 身份交叉核验；`awsOriginAuthenticated=false`、`operatorSessionAuthenticated=false`、`snapshotAvailable=false`、`canExecute=false`。
- `sanq_install_peer.observe_one_session` 仍接受调用者传入的任意 `snapshot_reply_supplier(review)`。现有 `EvidenceReview.inspect` 可以核 `authenticatedAwsSession: true` **这个输入声明的结构**，但无法证明是谁从 AWS 的认证会话读取数据。真实 `LiveChannel` 会通过受限 SSH **推进 VM 安装**，不能以“只读脚本”名义提前启用。
- 当前 `sanq-install.sh` 对外仍只开放 `status/check-target/evidence`，没有 `submit`；现有 FI-MAC-1B4 精确 sudoers 是**离线候选渲染器**，没有安装到生产。

**若要实现程序自动认可 AWS 来源，唯一可接受的真实来源性质**：在一个经过明确审阅、可信任的操作者执行环境中，使用具备授权的短期 AWS 身份，通过 AWS 官方 TLS/API **即时执行** STS 和 Lightsail 请求，并保持请求/响应与同一内存 `Review`/随机 challenge 和固定实例身份绑定。**静态 JSON、截图、用户声明、独立来源哈希、单次 CLI exit=0 片段不能独立成为 AWS 来源认证。**

## 二、现有 Mac 的明确兼容障碍

2026-12-05 G4 现场登记的 Mac 为 `Darwin macOS 10.15.8 x86_64`，`Python 3.14.10`，OpenSSH 8.1p1。AWS 官方 [CLI v2 安装及版本矩阵](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) 明确 **AWS CLI v2.21.0 至当前版本要求 macOS 11+**；v2.17.0–2.20.0 才支持 10.15+，且 AWS 早已结束对 Catalina 的新版本支持。

因此 **不允许默认在该 Mac 上安装最新版 AWS CLI，也不建议为绕过 OS 边界固定使用已停止主线更新的 CLI 2.20.0**。不能因 Mac 已能运行独立 Python 3.14.10，就推断 AWS CLI 自带打包运行时兼容旧系统。真正实现前先仅做 Mac/操作机的只读系统版本、CLI 版本、二进制来源及身份方式核对。

## 三、方案比较（已决定采用 B）

| 方案 | 可以达到的证据 | 影响/局限 | 建议 |
| --- | --- | --- | --- |
| **A：在受支持的操作者 Mac/同一受保护进程直接查询 AWS** | 独立可信执行器通过 AWS CLI/SDK 的已签名请求与 TLS 响应，按同一活 challenge 验证 STS 身份、实例、快照；可给出受限的会话来源观察 | 需要支持的 OS、受审 AWS CLI/SDK、短时凭据/权限；目前 10.15.8 不满足最新版 CLI | **已推迟至更换开发电脑后，届时单独授权** |
| **B：继续使用 AWS Console → CloudShell 人工审核** | [CloudShell 官方说明](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-aws-with-cloudshell.html)确认浏览器环境预认证、预装 AWS CLI；可以人工查看同账号/区域的实例、challenge 命名快照及 available 状态，不需要 Mac 安装 CLI | CloudShell 输出**复制到 Mac 后不是签名收据**；除非新增独立受审的可信传输/签名及身份绑定，现有程序只能标记“人工见证/结构匹配”，**不得设置 `awsOriginAuthenticated=true` 或放开自动安装** | **当前已选择：最少改动的人工取证方案** |
| C：在旧 Mac 引入另一个 Python AWS SDK、手写 SigV4 或开发云端签名证明 | 可设计程序级 API 调用/证明机制 | 新依赖/钥匙/认证链、可维护性与安全成本增加；长期旧 OS 风险不消失 | 暂不推荐；须单独技术、供应链与 IAM 审批 |

**已选择 B**：当前只实施**纯人工、非授权**的 CloudShell 取证流程，保留现有 fail-closed；程序认证 A 明确推迟到用户更换开发电脑之后再单独审阅/批准。若仍坚持在 10.15.8 上做自动闭环，应作为新增依赖/架构例外独立评审，而不是修改原验证器返回 `true`。

## 四、方案 A 的将来实现边界（未获授权；本批不编码）

- **IAM 最小权限分离**：只读身份仅申请 `lightsail:GetInstance` 与 `lightsail:GetInstanceSnapshot`，用 `sts:GetCallerIdentity` 确认账号与精确批准的操作者角色。是否能对这些 API 进一步按资源 ARN 约束，必须依照 [Lightsail IAM service authorization](https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html) 实际 Resource type/Condition 测试，不能臆测 ARN 级 Resource 生效。**不授予**快照创建、修改、删除、重启实例或网络规则变更权限；快照创建维持人工单独审批/身份。
- **受保护调用来源**：固定受审 AWS CLI/SDK 版本及可执行文件完整性、固定参数/输出 JSON、账号/区域/角色、可信 OS 证书校验；拒绝任意 CLI、profile/endpoint/代理/CA 重定向、shell、自动更新和用户指定 AWS 命令。不接受用户上传/粘贴 JSON 作为程序认证结果；静态环境变量和凭据不得进入仓库、日志或远端 SSH/VM。
- **单个代次**：只在 VM 第二帧经 `Review` 检查之后、取得唯一 `installationId`/`challenge` 才能调用只读 AWS；要求审核该 challenge 之后**人工手动**创建的正确 `sanq-runtime-<challenge>` 快照，再通过真实 AWS API 验其 `available`、`fromInstanceArn`、同账号/区域/系统盘/时间顺序，形成同一操作者会话的有限内存观察。读到 pending/缺失/跨区/源变更/超时/凭据过期一律 fail-closed 或 UNKNOWN，绝不重交、解冻或自动重试安装。
- **不可跨越的授权门**：只有独立审阅完成真实来源适配器、非营业维护窗口、精确 sudoers 临时部署及撤销、Mac 离机 fsync/回读、VM 私有原件/两锁和故障冻结后，才**另行审批**把来源可信的供应者接到私有 `sanq_install_peer`；公共 `sanq-install.sh submit` 是更后面的独立 gate。即使确认 snapshot available，也不自动证明 `restoreProven`、`installationComplete` 或业务健康。

## 五、方案 B 的人工只读流程（未来现场仍需专门批准）

操作者通过官方 AWS Console CloudShell 已认证的控制台会话人工核实 STS 账号及角色、准确 Lightsail 实例 ARN/region/系统盘；在单次已明确批准的运行窗口内查看 VM 挑战名，在独立授权下创建快照，确认相同账户/区域/实例及 `state=available`。同时把脱敏的 CloudShell 会话证据、挑战/快照 ARN、核对时间和实际操作人记入原 FI-MAC 审计记录；如需将结构化数据交给现有离线交叉核查器，只输出 **`CLAIMED_AWS_METADATA_STRUCTURALLY_MATCHED`**，绝不把拷贝数据升级为 AWS 认证声明。

**当前文档仅为步骤设计，不指令任何人立即连接生产、创建快照或执行 CLI。** 若用户以后希望把这种人工审阅视为足以允许安装的权威，则必须明确改变已有来源信任合同，先提交与程序认证方案的差异、风险与事故回退，再获另外**明确授权**；不能以“用户点击确认”替代已有保护项。

## 六、已作决定与后续独立准入

**用户已经选择 B（人工 CloudShell 非授权取证 runbook）**，该选择已记录；不继续要求本阶段选 A，也不因此自动开始 AWS API/凭据适配器实现。以后更换开发电脑，再独立核验新操作机/CLI/身份及来源合同，另行批准 A。B 目前尚不能满足原自动来源认证门禁；若需要在现有电脑条件下实际启用首装，必须先提出**单独人工准入合同变更**（受控人工证据、授权、失败冻结和责任边界）供用户审议，不能隐式将来源信任降级。

以上均未在本批修改系统、依赖、sudoers、SSH、Python 运行时、AWS、主机防火墙、数据库或正式 Runtime 更新/安装入口。**G5 正式客户端端到端 BLOCKED，生产 Runtime 首次安装及 sudo 切换 NO-GO。**
