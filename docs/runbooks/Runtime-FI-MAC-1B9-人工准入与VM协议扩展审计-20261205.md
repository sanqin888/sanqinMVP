# Runtime FI-MAC-1B9 — 人工批准原件、VM 快照协议兼容与有限等待窗口审计（2026-12-05）

> **当前状态：D3A_SOURCE_CI_VERIFIED / D3B0_MAC_LOCAL_PREFLIGHT_PASS / G5_POST_INSTALL_PRE_OPERATION_APPROVED / B2_R1_LOCAL_SOURCE_AUTHORED / CI_NOT_RUN / B1_B2_READINESS_OPEN / LIVE_NOT_EXECUTED / PRODUCTION_NO-GO。** PR #3097 CI #7899 已合并；D3-B0 Mac 真机本地预检有操作者成功回执，B1/B2 权限、真实快照与 G5 尚未验收。当前状态以 0G 为准。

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
