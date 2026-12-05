# Runtime G4 — Mac SSH、TTY 与密码 sudo 验收（2026-12-05）

> **最新状态：G4_NATIVE_MAC_SSH_HISTORICAL_PASS / G4_MAC_LOCAL_PREFLIGHT_PASS / CURRENT_G3_LAB_DIRECT_MAC_SSH_NOT_RUN / G5_FORMAL_CLIENT_E2E_PENDING / PRODUCTION_SUDO_CUTOVER_NO-GO。**
>
> 本文整理已提交的现场回执及 [2026-11-22 AWS 演练报告](Runtime-AWS实机sudo重初始化与离线救援演练报告-20261122.md)。以真实回执为依据，**不把历史 PASS 错记为 2026-12-05 当前实验机直连 PASS**。此处的 G4 是 Mac SSH/TTY 通道验收，不是 D4 隔离网络文档中的同名阶段。

## 1. 结论与不重复测试决议

**11 月 22 日已经完成的原生 Mac SSH/TTY/交互 sudo 验证不再重复。** 该结论独立于后续新实验机的 IP、防火墙、公钥与 Instance ID 差异。无需为重复基础 SSH 实验另建密钥、另开 Lightsail TCP 22，也无需重复快照建机。

| 验证范围 | 证据 | 结论 |
| --- | --- | --- |
| 2026-11-22 Mac 原生 SSH `-tt` 与密码 sudo | 正确密码返回 UID 0；错误密码连续拒绝；Mac `stty -g` 还原；受信 hostkey 与临时 `known_hosts` | **历史 PASS** |
| 2026-11-22 Lightsail 跨实例恢复后 Mac SSH | 不同 Instance ID；恢复机受信主机密钥核验、Mac 公钥登录及 sudo 密码测试 | **历史 PASS**（旧 sudoers 文本幂等 FAIL 另记 G3） |
| 2026-12-05 Mac 本地 `local-check` | Darwin 10.15.8/x86_64，OpenSSH 8.1p1，Python 3.14.10，TTY `/dev/ttys000`，`/bin/stty -g` 成功；`sanq-deploy.sh local-check` RC=0，`sanq-deploy-manual.sh --help` RC=0 | **本地兼容性 PASS**；并未执行正式客户端 SSH |
| 2026-12-05 实验机 SSH | `i-002a5674e6ab441d3`、Ubuntu 22.04.5/cloud-init 26.1；`sshd -t` PASS；Ubuntu 密码状态 P，浏览器 SSH 可用 | **只读现场状态已观察** |
| 2026-12-05 实验机 Mac 直接 SSH | 防火墙仅 `lightsail-connect`，`authorized_keys` 所见唯一默认 RSA 与 Mac Agent Ed25519 不匹配 | **NOT RUN**，不是历史 G4 功能回退 |
| `sanq-deploy-manual.sh status` 真正远端执行 | 当前实验机 `RUNTIME_RELEASE_TASK_ABSENT`，尚无真实 plan ID/完整已审安装 | **G5 BLOCKED**，不可冒充 G4 PASS |

11 月 22 日完整真实测试的相关段落见 [AWS 报告](Runtime-AWS实机sudo重初始化与离线救援演练报告-20261122.md)；历史回执不可被后来未执行的测试覆盖。

## 2. 2026-12-05 额外现场事实（保留供追溯）

- Mac 本地 Git：`HEAD=ad8d7a18ff023c42b4f150e63640c069d390aaba`；`origin/dev=50d11171d91b0b7eb700af0894685072f8bc49e5`；`behind 4`，工作树干净。已核对差异为 G3 文档与离线测试，**未改变正式人工 Mac 客户端源码**；Mac 仍未执行 `git pull`。
- Mac Agent 唯一 Ed25519 公钥指纹：`SHA256:ZVFCYycHOGd2VnIPXmvO+HQwit2hB8v5l94NH9unT1E`；实验机 `authorized_keys` 所见 Lightsail 默认 RSA 指纹不同。不推断所有 SSH CA/证书路径必然失败。
- 实验机 Ed25519 **主机**公钥指纹：`SHA256:TfNYqb8n8yAx6CIrScXKeQi//LRvmEPfM0z+1rR76xc`（与用户登录公钥及 Lightsail 用户 CA 有别）；再次浏览器回执一致。
- `sshd -T -C` 对 Mac 来源的有效设置：`pubkeyauthentication yes`、`passwordauthentication no`、`kbdinteractiveauthentication no`、`authorizedkeyscommand none`、`authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2`、受信 `lightsail_instance_ca.pub`。
- 当前实验机仅开放 Lightsail Browser SSH 的平台别名。**不授权直接修改 AWS 防火墙、不添加测试密钥、不覆盖 Mac 固定的 `~/.sanq-deploy` 生产目标及 hostkey pin。**
- 早期预检脚本把 `stty` 错写为 `/usr/bin/stty`，已更正 `/bin/stty` 并取得成功回执；不能把路径笔误记成 Mac 终端失败。

## 3. 与 G3 豁免和 G5 的边界

用户已明确批准仅豁免 **G3 新候选跨不同 Instance ID 的 sudoers SHA 重复实验**：`G3_NEW_CANDIDATE_CROSS_INSTANCE_SHA_WAIVED`，**未执行，不是 PASS**。旧候选 2026-11-22 已验证跨实例恢复能力，但 sudoers 重复规则 1→2 的旧问题确实 FAIL；新 cloud-init 26.1 完整块在**同机**连续两次 `clean --reboot` SHA 不变 PASS。二者不得混淆。

G4 的历史原生 SSH/TTY PASS **不能**代替 G5 正式客户端 `sanq-deploy-manual.sh status <真实plan-id>`。G5 需要真实完整 Runtime 工具、受审身份/hostkey、既有状态及业务依赖，而不是在空实验机上复制单个文件或伪造状态。详见 [G5 准入及阶段状态](Runtime-G5-formal-status-readiness-20261205.md)。

## 4. 以后需要直连新实验机时的限定门禁（目前不执行）

只有当**独立新目的**确需访问时才另行评估：受信 Ed25519 hostkey 独立核验、专用公钥授权、Mac 最新公网 IPv4 精确 `/32` 临时 TCP22、保留 `lightsail-connect`、不开放全网、不污染 Mac 生产 profile、试毕撤销。真实 Mac/VM 操作、AWS 配置或生产切换均须对应独立授权。

**本次文档收口：历史能力确认；不进行重复 G4 原生 SSH 演练；生产 sudo 权限切换仍 NO-GO。**
