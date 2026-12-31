# Runtime R4-P4-C 最终入口与现场验收合同

> 2026-12-31（America/Toronto）｜R4-P5-C `SOURCE_LOCAL_REVIEW` / `CI_PENDING` / `FIELD_PREFLIGHT_BLOCKED_LOG_ANCHOR`。准确基线 `dev@3dd3d3323171dcd29e6a2116927bf981390bc40b`（P4-C PR #3144 已合并，CI 全绿据操作者确认）。当前仅修正源码、回归及合同，未经本轮远端提交授权；不改变生产权限、不再暂停 Timer、不重放已结束轮次，不解除生产 gate。

## 2026-12-31 现场证据与 R4-P5-C 修正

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

**P5-C 源码合同（本地待审）**：仅对精确 `/var/log` 的 root:syslog 0775 放行这一已审布局，正反 NSS 名称/GID、非 root syslog 账户、主组及显式/枚举的主组成员核对；其余目录仍拒绝组/其他写，日志仍为原 root/www-data UID、regular/单链接、非组/其他写。以固定路径逐级 `O_DIRECTORY|O_NOFOLLOW` + dir_fd 开启和保持整条目录 FD，逐级核 device/inode/uid/gid/mode 及当前链接；日志只读 no-follow/nonblocking。原保护 `LivePins` 的 systemd MainPID/InvocationID、bootId、master startTicks 和 root master 进程观测前后绑定；通过固定 `/proc/<master>/fd` 与有界 fdinfo 验证该 master 持有指向同 device/inode 的可写 O_APPEND FD；未关联、轮转、替换、权限或代际漂移均拒绝。原 offset/完整行/尾部摘要/16 MiB 上限、标签方法路径状态及唯一性、证据过期与 guard 继续适用。持久 prepared anchor 新增目录链、文件元数据与 writer generation 投影，不保存原始日志；这证明当前日志与受保护 Nginx master 的 inode 关联，不是对已被攻陷的 root/日志所有者或所有历史日志的密码学来源证明。

三个真实使用边界均从原保护传入同一个 fixed read-only runner 和 pins：VM preflight、admission 前、同进程 Origin/Public（含 current 重读）。未新增外层文件或改变 launcher 22 项名字、正式交付成员、正式 installer、sudoers、签名协议、HTTP 矩阵、授权/写入 gate。新源码只在隔离源码 workspace，测试已增补、MCP 未执行，CI 待；实际 master FD、额外 NSS 主组核对及附加只读耗时仍须 VM 验收。

**下次窗口前置**：经授权提交并最终 CI 全绿、合并后，使用新的准确 commit 重新独立审核两端全部 22 源码 SHA/manifest 与 config pins；launcher 字节和不变的 SSH host、双方公钥信任原件分别重新核验，保留旧 source/round/receipt（不可覆盖旧轮次）。签名 key 本次已因 3600s agent lifetime 到期，Mac 下次预检前独立重载既有 operator 身份（不重建密钥、不改 SSH 配置），验证真实 agent signer；先在不重新暂停 Timer 的只读 inventory 核 syslog 主组账户、当前 Nginx master 对应 O_APPEND FD 与真实日志 identity。新的正式预检须另获 fresh R3 Protection/新窗口授权与 scope/config，根据真实耗时验收；原轮次已恢复 Timer，不可重用。最终仍需完整正向 preflight 和后续独立授权的组合验收；保持 `LIVE_MUTATION_ENABLED=False`、`canExecute=false`、`restoreProven=false`、G5 NOT RUN、正式 D4/Drive DB DEFERRED、PRODUCTION NO-GO。

## 1. 固定边界

- `LIVE_MUTATION_ENABLED=False` 原代码不变；Mac 与 VM 的 witness / isolate / exit 在 gate 关闭时均拒绝；仅已授权的 read-only preflight / 历史 review 可以走认证路径，其中 review 仍需既有真实历史签名原件和 receipt。不得为测试在现场覆盖 gate。
- 不修改 `install_minimal_executor.py`、正式启动器、固定 5 Bootstrap / 17+Manifest Runtime / 9 helper / 3 drop-in / 32 Kit / 15 Mac 交付成员、sudoers、业务模块、DB、依赖或 CI 门禁。P4 使用独立外层源码，绝不调用 installer task、retain、start、stop-post、迁移或恢复。
- 原 Linux Lab D4-E/D5/D6/D7 与 D8 原始证据继续有效，覆盖单项原语，不代表新的完整 SSH/签名会话通过。G5 NOT RUN、正式 D4 DEFERRED、Google Drive DB 回读 DEFERRED、restoreProven=false、PRODUCTION NO-GO。

## 2. 待审现场材料（不能由本轮现场自证）

两端先由操作者在已审阅的**最终远端 head/准确 commit**上独立核源码；随后才另批授权布置私有目录。不能使用当前未提交分支、可变 tag、用户可写 staging 或现役 Runtime 的 Python 作为 VM 提权执行来源。不要重新用 live 文件计算「可信」历史 pin。最终 head 未产生前不构造假 manifest/hashes 或实际信任文件。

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

以下是后续**另批授权、材料完备后**的候选 Mac 入口，不是本轮可执行生产命令。Mac CPython 3.14.10 / VM CPython 3.10，使用 `-I -S -B`。沿用现有固定 SSH profile、agent 身份和 SSH options；唯一远端命令为固定路径 `sudo -k -S -p SANQ_R4_SUDO_PASSWORD: -- /usr/bin/python3 -I -S -B /opt/sanq/perimeter-entry/sanq_outer_launch.py vm`，无任意参数/远端 shell、无 NOPASSWD 变更、无 PTY/agent forwarding；操作者仅在本地 TTY 无回显输入一次 sudo 密码（仅通过固定 SSH stdin，非 argv/env/日志/回执；不保存密码，Python 进程内短暂处理）。VM signed readiness 返回后才发送首个协议 frame，避免 sudo 读取业务协议数据。错误密码、额外诊断、无 prompt、错 host pin、错签、超时均停止，不自动重试。Mac 实际 Catalina/OpenSSH 8.1 是否支持当前真实 -Y sign/verify、sudo prompt 和 pipe 行为必须实测。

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
| 固定 source/原件/错 pin | 22 精确文件、配置/签名/host 原件、错 file/symlink/额外 import 拒绝 | P4-C 真材料 provisioning PASS；P5-C 新 manifest/CI PENDING |
| 两端真 signer / 固定 sudo / 端到端 pipe | Mac Catalina 实际 CPython/OpenSSH、VM Jammy，同一已核 source、正负签名、错误 sudo 一次、原 profile pin | P4-C 实际双签、反例和固定 sudo PASS；完整签名 pipe NOT RUN |
| 历史归档/Bootstrap | 原 3 archive bytes+device/inode、5 old bootstrap、4 retained、failed manager exact | P4-C 实际 FULL_R3_HISTORY_PASS |
| P4-A/B/C 组合 | CI 聚焦合成链真实 core journal / Clover companion / WorkerDrain / VMExchange；全量 ops-checks 与 Py3.10，实际 Lab 既有单项证据复用 | P4-C CI 全绿（据操作者）；P5-C 回归已写，CI PENDING |
| 日志可信路径及 writer | Jammy root:syslog 0775 仅精确路径例外；no-follow dir_fd 链、单链接 regular log、原 inode/master 可写追加 FD、代际/路径漂移及轮转拒绝 | 旧现场 LOG_ANCHOR BLOCKED；P5-C 源码待审，实际新 preflight NOT RUN |
| 超时、断线、进程 | 在非生产系统做 witness/隔离/公探针中断、SSH HUP、Mac/VM kill、超时、子进程退出，保留 intent/未知、不自动重播；记录各阶段 wall time、最长 guards | P4-C 8.013s fail-closed；未证实 live deadline 充足 |
| Timer 独立恢复 | 无 signed ACK 不提示执行；过早恢复拒绝；部分恢复、service failure、排队、catch-up 完整时钟、超时拒绝；成功仅可在人工恢复后 fresh business | 独立现场恢复 PASS，三个无新触发且稳定 idle；签名 exit 组合 NOT RUN |
| 完整现场 | 新鲜准确 R3 Protection、原双锁、正确候选、原 generation、Origin/Public 32/32 + HTTP/loopback/log tag；独立 exit 与三 GET/端、真实 Timer catch-up、原环境读回 | 新 Protection 旧轮次 PASS；正向 preflight BLOCKED；完整组合 NOT RUN；PRODUCTION NO-GO |

完整隔离与独立复业需要另批正式授权；实际 trust 配置须先审核和布置，read-only preflight、Mac/VM 签名与实际总时间预算须先通过。若仍有阻断，集中在本入口修复，不重复拆分 D1-D8。CI 只证明源码/自动化；正式首装项目未结束。
