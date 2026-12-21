# AutoNodes 每日报告

生成时间：2026-12-21 07:35:05

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/86 |
| 原始节点数 | 97372 |
| 去重后节点数 | 29636 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1673 |
| verified 输出数 | 2 |
| global 输出数 | 300 |
| all 输出数 | 29636 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 22.3 |
| fetch | 8.4 |
| generate | 9.5 |
| geo | 1.6 |
| probe | 76.5 |
| real_test | 144.7 |
| tcp | 60.6 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 10 | 9 | 1 | 90.0% |
| shadowsocks | 1281 | 1225 | 56 | 95.6% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 457 | 439 | 18 | 96.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 75 |
| 204:all-targets-unavailable | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4759 |
| TimeoutError | 3248 |
| ConnectionRefusedError | 841 |
| OSError | 240 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 640 | 0.953 | 8359 |
| mheidari-all | 1.0 | prefer | 623 | 0.961 | 16444 |
| Au1rxx-base64 | 1.0 | prefer | 470 | 0.953 | 1992 |
| 0xRadikal-all | 0.767 | prefer | 12 | 1.0 | 12646 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| ermaozi | 0.275 | observe | 1 | 1.0 | 505 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 6 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 6 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| Au1rxx-base64 | 0.953 | 448 | 22 | 470 |
| Surfboard-tg-mixed | 0.953 | 610 | 30 | 640 |
| mheidari-all | 0.961 | 599 | 24 | 623 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| 0xRadikal-all | 1.0 | 12 | 0 | 12 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 4.09 | 0 |
| SoliSpirit-all | 14202 | yes | 2.9 | 0 |
| 0xRadikal-all | 12646 | yes | 0.21 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 3.05 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.31 | 0 |
| barry-far-vless | 5100 | yes | 2.54 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 2.43 | 0 |
| Surfboard-tg-vless | 4896 | yes | 3.71 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 2.68 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.3 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| verified_drop_50pct | verified output dropped from 75 to 2 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |
| trojan | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 75 |
| 204 | 2 |
