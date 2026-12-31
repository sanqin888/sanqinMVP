# Runtime R4-P4-C 最终入口与现场验收合同

> 2026-12-31（America/Toronto）｜`SOURCE_LOCAL_REVIEW` / `CI_PENDING` / `FIELD_NOT_RUN`。准确基线 `bb4b972def098442911080d6420d25cd013da9a5`（PR #3143，R3 实况保护接线已合并）。本批只完成候选源码、回归与现场材料合同，未提交、推送、部署、生成实际密钥或改变生产。不是正式首装或复业授权。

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

1. preflight 真签名 handshake、准确 source/配置、R3 历史 pin、原双锁、现役基础、log 元数据与原候选环境；仅正常只读保护状态，不能推导 START。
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
| 固定 source/原件/错 pin | 22 精确文件、配置/签名/host 原件、错 file/symlink/额外 import 拒绝 | SOURCE_LOCAL；CI PENDING |
| 两端真 signer / 固定 sudo / 端到端 pipe | Mac Catalina 实际 CPython/OpenSSH、VM Jammy，同一已核 source、正负签名、错误 sudo 一次、原 profile pin | NOT RUN |
| 历史归档/Bootstrap | 原 3 archive bytes+device/inode、5 old bootstrap、4 retained、failed manager exact | 文献原件已核；现场 NOT RUN |
| P4-A/B/C 组合 | CI 聚焦合成链真实 core journal / Clover companion / WorkerDrain / VMExchange；全量 ops-checks 与 Py3.10，实际 Lab 既有单项证据复用 | 回归已写；CI PENDING |
| 超时、断线、进程 | 在非生产系统做 witness/隔离/公探针中断、SSH HUP、Mac/VM kill、超时、子进程退出，保留 intent/未知、不自动重播；记录各阶段 wall time、最长 guards | NOT RUN；未证实 live deadline 充足 |
| Timer 独立恢复 | 无 signed ACK 不提示执行；过早恢复拒绝；部分恢复、service failure、排队、catch-up 完整时钟、超时拒绝；成功仅可在人工恢复后 fresh business | 合成测试已写；现场 NOT RUN |
| 完整现场 | 新鲜准确 R3 Protection、原双锁、正确候选、原 generation、Origin/Public 32/32 + HTTP/loopback/log tag；独立 exit 与三 GET/端、真实 Timer catch-up、原环境读回 | NOT RUN；PRODUCTION NO-GO |

完整隔离与独立复业需要另批正式授权；实际 trust 配置须先审核和布置，read-only preflight、Mac/VM 签名与实际总时间预算须先通过。若仍有阻断，集中在本入口修复，不重复拆分 D1-D8。CI 只证明源码/自动化；正式首装项目未结束。
