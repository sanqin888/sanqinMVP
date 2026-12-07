# Runtime G3 — A+D 方案决议与 AWS 连续重新初始化回执（2026-12-05）

> **决议：USER_APPROVED_A_PLUS_D / G3-1_AWS_26_1_DOUBLE_REINIT_PASS / G3-2_CA_TEXT_IDEMPOTENCE_FAIL_RISK_ACCEPTED_WITH_GATES / G3_PRODUCTION_SUDO_CUTOVER_NO-GO。**
>
> 本记录仅依据操作者于 2026-12-05 在当前对话提交的 AWS CloudShell、Lightsail 浏览器 SSH 输出和两张主机密钥警告截图；未通过 MCP 独立登录 AWS 实例，亦未从 AWS 平台审计日志独立证实每一步。保留 [2026-11-22 旧版 25.2 AWS 报告](Runtime-AWS实机sudo重初始化与离线救援演练报告-20261122.md) 的历史 **sudoers 1→2 / CA 1→2** 失败事实，不以此次成功覆盖。

## 2026-12-05 后续决议：新版跨实例 SHA 重复验收 WAIVED

用户在独立审阅后明确授权将“为完整 cloud-init 26.1 候选再额外创建一个不同 Instance ID，以观察 sudoers SHA 是否一致”的单项由生产前阻断改为 `G3_NEW_CANDIDATE_CROSS_INSTANCE_SHA_WAIVED`。它**没有执行，也不作 PASS**。依据是 11-22 旧候选 AWS 快照跨身份恢复的密码 sudo、Mac SSH 与离线救援实演，以及 12-05 新候选同实例 reboot / 连续两次 clean 后 SHA 稳定；两者组合为合理工程判断，**不是对新候选跨身份行为的直接证明**。本文件以下提到“新版候选跨实例尚未验收”的段落仍为历史事实，但该单项不再是本次生产 sudo 切换强制前置。新版本、异构平台、source identity/CA 或真实恢复失败应重新评估豁免。其余备份/恢复、G4/G5、公钥及按来源 sshd 验证、生产切换单独授权均继续阻断。G4 操作准备详见 [Mac SSH/TTY 只读验收](Runtime-G4-Mac-SSH-TTY-acceptance-20261205.md)。

## 2026-12-05 — G3 实验实例与快照保留/清理审阅（无删除授权）

用户询问 `SanQ-G3-LAB-20261205` 与测试快照是否仍需保留。**建议暂时保留**，以防 G3/G4 生产 sudo 切换前仍需在现有实验环境复核 SSH 主机身份、sudo/备份权限与恢复链；`SanQ-G3-BASE-20261205` 是最初基线，`SanQ-G3-SUDO-READY-20261205` 是有回执的密码 sudo 候选恢复点，两者目的不同。跨实例原字节 SHA 的狭义重复验收已获 WAIVED，未来不应仅为此额外新建实验 VM；**当前 G3 机器也没有可充当 G5 正式 `<plan-id>` 的业务 Runtime 材料**。若确认这些用途已经结束，且保存了实验结果、版本/原件 SHA、网络/主机密钥与可恢复材料，可在**用户另行明确批准删除操作**后清理实验机，再按确实需要的回退用途决定保留一份或两份测试手动快照；不可将删除实例误认为自动清理手动快照，也不得把测试机停止当作终止计费。生产历史手动快照 `Sanq-AWS-1795323254` 不属于实验资源，不在本次清理范围。此处仅本地审阅、不调用 AWS、不创建或删除资源。详见 [FI-MAC-1B8 实验资源与准入](Runtime-FI-MAC-1B8-受限人工见证离线合同-20261205.md)。

## 1. 用户决议与风险接受边界

用户于 2026-12-05 明确选择 [G3 最小方案](Runtime-G3-cloud-init与Lightsail幂等性收口-20261122.md) **A + D**：

- **A — sudo：** 继续采用 SanQ 方案 B 的有效 default_user 配置，事先设置并核验 ubuntu 密码；一次性原子替换 cloud-init 的 sudoers 生成物时**保留完整官方注释/规则块**，不改 cloud-init 包或引入新的 root helper。实际目标是重启及同版重新初始化时 sudoers 字节/权限稳定、无普通管理员全量 NOPASSWD。
- **D — SSH CA：** 不接管 Lightsail user-data，不增加 post-init 清理程序，不自动删除、重排或禁用 `TrustedUserCAKeys`。用户**有限接受**在同一已核实 CA 公钥、路径、有效认证策略不变情况下，平台脚本重复追加相同指令的残余风险；**这不构成严格文本幂等通过，也不是对不同 CA、任意增长、版本更新或 Include/Match 变化的通用放行**。
- 这个决议**仅批准方向和已有范围内的风险接受**，不授权更改生产 `Sanq-AWS` 的 sudoers、cloud-init、SSH、Mac 客户端、备份，亦不授权新建长期 root 执行器、变更平台 user-data、部署 Runtime 或合并本次文档 PR。任何未来生产切换仍须逐项授权。

## 2. 实验身份和恢复前置

| 对象 | 操作者回执 |
| --- | --- |
| 测试实例 | `SanQ-G3-LAB-20261205`；Lightsail `ca-central-1a`；`ubuntu_22_04` / `small_3_0`；公网 `16.55.48.83` |
| Instance ID / datasource | `i-002a5674e6ab441d3`；`DataSourceEc2Local`；两轮 clean 后不变 |
| OS / cloud-init | Ubuntu 22.04.5 LTS / 已安装 Ubuntu 包 `26.1-0ubuntu1~22.04.1` |
| 网络隔离 | Lightsail 入站只见 TCP/22 和 `lightsail-connect` 别名；不证明出站隔离 |
| 初始恢复快照 | `SanQ-G3-BASE-20261205`，60 GB，`available` |
| 切换后恢复快照 | `SanQ-G3-SUDO-READY-20261205`，60 GB，`available` |
| Root 与账户 | 切换前独立 root 浏览器会话和普通 ubuntu 会话；`passwd -S ubuntu` 显示 `P`，`su - ubuntu` 成功；未报告密码内容 |

## 3. A：准确的源码与 sudoers 行为证据

操作者读取该实例已安装的 `/usr/lib/python3/dist-packages/cloudinit/distros/__init__.py`，`Distro.write_sudo_rules` 第 1251–1290 行：为 ubuntu 组装 **前导换行 + `# User rules for ubuntu` + 权限规则 + 尾随 LF**；如果整个 `content` 已存在则不再 `append_file`。这次依据的是**26.1 实际安装源码**，而非把旧 25.2 的推导未经验证套用到新版本。

有效合并配置实测为 `name=ubuntu` / `lock_passwd=False` / `sudo=['ALL=(ALL:ALL) ALL']`。方案 B drop-in 为 `/etc/cloud/cloud.cfg.d/99-sanq-sudo-password.cfg`，`root:root 0644`；其 `system_info` 字段在 schema 验证时出现 deprecated 提示，**有效合并 PASS 不保证未来新版本仍支持同一路径**。

操作员先保存原始 `90-cloud-init-users` 的 root-only 字节备份并生成完整官方规则块候选，`visudo -cf` 和最终 `visudo -c` 通过；之后在隔离机原子切换。两个浏览器 SSH 会话的 sudo 验证分别证明：`sudo -k; sudo -n /usr/bin/id -u` 被拒绝，正确密码的交互 `sudo /usr/bin/id -u` 返回 0；从独立新浏览器 SSH 会话重新登录后同样成功。普通 reboot、第一次与第二次 `cloud-init clean --reboot` 均有操作者回执。

| 量测 | 原始默认首启 | 密码 sudo 切换后 | 普通 reboot | 第一次 clean | 第二次 clean |
| --- | --- | --- | --- | --- | --- |
| `90-cloud-init-users` SHA-256 | `e0568530…17f2` | `0d9ae753…c656e` | **相同** | **相同** | **相同** |
| ubuntu 专属授权 | 1 条 `NOPASSWD:ALL` | 1 条密码 `ALL=(ALL:ALL) ALL` | 1 条密码 | 1 条密码 | 1 条密码 |
| 方案 B SHA-256 | 不存在 | `3617cb7d…bccf6de` | **相同** | **相同** | **相同** |
| 账户密码状态 | `L` | `P` | `P` | `P` | `P` |
| 非交互免密 sudo | 首启可用 | 被拒绝 | 被拒绝 | 被拒绝 | 被拒绝 |
| 交互密码 sudo | 尚未配置 | 通过 | 通过 | 通过 | 通过 |

准确固定摘要：
- sudoers 候选与随后三轮活动文件：`0d9ae753040fa29a6993499dc35c6562615ed405a4559c56ff8d9c5f2f1c656e`。
- 方案 B：`3617cb7d07f492bd88fea70238da79fc4c184fb62918df1c1dccee7d4bccf6de`。
- 原始 sudoers：`e056853032d07adec03a366b22bd19951c63d0cb6e0795063d77b6dc594d17f2`。

**结论：G3-1 当前实验机、当前 26.1 包和两次 clean 路径的 sudoers 字节幂等与密码认证通过。** 不证明任意历史混合授权、未知 cloud-init 版本、全新镜像首次启动前预置 B、从快照恢复到**新 instance ID**后的本版候选或生产状态。组 `%sudo ALL=(ALL:ALL) ALL` 与用户同权限各一条，不是两条 cloud-init 追加规则。

## 4. D：Lightsail CA 重复追加的真实失败与有限等价性

| 量测 | 正常 reboot 后 / 第一次 clean 前 | 第一次 clean 后 | 第二次 clean 后 |
| --- | --- | --- | --- |
| `TrustedUserCAKeys` 文本行数 | **1**（第 124 行） | **2**（124、126） | **3**（124、126、128） |
| `sshd_config` SHA-256 | `5025cd37…007c2` | `1b0d4b77…e1e06` | `633310d2…4d397` |
| CA 公钥 SHA-256 | `2c1d9136…64cb6` | 不变 | 不变 |
| `sshd -t` | PASS | PASS | PASS |
| 默认 `sshd -T` | 公钥 yes；password/keyboard-interactive no；固定 CA 路径 | 同值 | 同值 |
| 浏览器 SSH | PASS | 主机密钥记录变化，重置后重新登录 PASS | 同样重置后登录 PASS |

CA 公钥摘要：`2c1d9136e0accc654d79475cbdd242e9ef2b6ced9b2e19cfe7dc18348e464cb6`；公钥指纹 `SHA256:sk2T56lTRUUzUYhWPuvjXOO4QhRzaSJ07z81xsEabkw`（RSA 4096）。

**严格字节幂等明确 FAIL；只有本次受控重复、相同 CA 文件且默认 SSH 有效选项未变化这一狭窄事实得到支持。** 浏览器重新连接证明功能可用，不能代替 Mac SSH 公钥、`sshd -T -C` 按来源/Match 逐项验收。两次出现主机密钥指纹不匹配，操作者在受控实验中点击 AWS 浏览器「重置记录」后恢复连接；**新主机指纹没有在对话中形成独立可信通道双向比对证据**，不能把重置动作称为完整身份安全验证。当前没有执行新候选快照恢复新实例测试，也没有重新运行正式 Mac Runtime CLI 端到端。

## 5. A+D 未来准入、禁止项与触发复审条件

1. **普通部署不是 cloud-init clean。** 正常 Runtime 更新不得调用 `cloud-init clean`、`cloud-init single` 或反复重写平台 `sshd_config`；不因 CA 重复增加新 root 清理程序。
2. **每次受控重初始化必须批准、核恢复点和身份。** 预先记录 sudoers/方案 B/sshd_config/CA 原件 SHA、目标 instance ID、云包版本、CA 行数、CA 指纹和备份恢复通道；事件后比对结果，逐项检查 `visudo -c`、`sshd -t`、`sshd -T -C`、新 SSH 登录、冷缓存 sudo 密码挑战；如遇新 hostkey，独立核验后才更新 pin。
3. **D 的有限接受不是无限增长许可。** 仅允许被独立审查并记录的**同路径、同 CA 公钥且相同有效策略**的重复；如果 CA 行数量出现超出已审阅事件的增加、前置不同值、Include/Match 顺序变化、CA 轮换/路径/文件权限或指纹变化、SSH 认证漂移、失联、版本升级或未知平台脚本行为，立即 **NO-GO** 并重新审查，不自动删行或跳过 SSH 验证。
4. **sudo 必须 fail-closed。** 原件回退包与恢复快照可用、原子切换/权限和 SHA 校验、无普通用户全量 NOPASSWD、`ubuntu P`、密码 sudo 冷缓存验证；生产备份 helper 的精确免密规则由原 owner 单独验收，不能为了修复 sudoers 引入泛化例外。
5. **剩余生产门禁：** 新版候选从快照恢复到不同实例身份的完整验收尚未执行；G4/G5 正式 Mac Runtime 人工 sudo TTY/只读 status 端到端、生产 VM 的准确来源/包/规则、自然备份成功、最新业务快照和离线恢复、生产维护窗口及独立审批均仍 OPEN。生产 sudo 正式切换持续 **NO-GO**。

目前两份 G3 测试快照有 `available` 回执；**未提供实验资源最终清理结果**，不可标记为 CLEANUP PASS。不要在未经批准的情况下清理现有快照或直接触及生产实例。

## 6. 仓库交接边界

本次仅把 **2026-12-05 已完成的实测与 A+D 决议**登记在 Runtime/Ops 文档，不新增源码行为、测试脚本、root helper、平台 user-data 处理、依赖、数据库或架构边界。前批 [PR #3086](https://github.com/sanqin888/sanqinMVP/pull/3086) 已合并 `dev@21847af83d1197e85b0804acfe69e2ba19e95b83`，其 CI #7875 SUCCESS；该 CI 只适用于当时提交的模型和文档，**不代表本批新文档已经运行 CI**。 
