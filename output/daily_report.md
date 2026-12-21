# AutoNodes 每日报告

生成时间：2026-12-21 12:48:50

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/86 |
| 原始节点数 | 98119 |
| 去重后节点数 | 30025 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1667 |
| verified 输出数 | 10 |
| global 输出数 | 300 |
| all 输出数 | 30025 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 20.2 |
| fetch | 8.7 |
| generate | 11.2 |
| geo | 1.4 |
| probe | 79.3 |
| real_test | 153.9 |
| tcp | 61.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| hysteria2 | 6 | 5 | 1 | 83.3% |
| shadowsocks | 1207 | 1161 | 46 | 96.2% |
| socks | 1 | 1 | 0 | 100.0% |
| vless | 518 | 497 | 21 | 95.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 66 |
| 204:all-targets-unavailable | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4820 |
| TimeoutError | 3294 |
| ConnectionRefusedError | 844 |
| OSError | 238 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 653 | 0.948 | 8302 |
| mheidari-all | 1.0 | prefer | 535 | 0.964 | 17165 |
| Au1rxx-base64 | 1.0 | prefer | 518 | 0.971 | 1992 |
| ermaozi | 0.742 | prefer | 13 | 1.0 | 531 |
| 0xRadikal-all | 0.593 | observe | 7 | 1.0 | 12787 |
| tg-V2SayFree | 0.401 | observe | 4 | 1.0 | 26 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.377 | observe | 3 | 1.0 | 472 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 10 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 10 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.948 | 619 | 34 | 653 |
| mheidari-all | 0.964 | 516 | 19 | 535 |
| Au1rxx-base64 | 0.971 | 503 | 15 | 518 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| tg-V2SayFree | 1.0 | 4 | 0 | 4 |
| 0xRadikal-all | 1.0 | 7 | 0 | 7 |
| ermaozi | 1.0 | 13 | 0 | 13 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17165 | yes | 3.65 | 0 |
| SoliSpirit-all | 14142 | yes | 4.23 | 0 |
| 0xRadikal-all | 12787 | yes | 1.04 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 3.09 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.95 | 0 |
| barry-far-vless | 5102 | yes | 3.88 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 3.77 | 0 |
| Surfboard-tg-vless | 4814 | yes | 3.26 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 2.38 | 0 |
| MatinGhanbari-all-sub | 3990 | yes | 3.15 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 66 |
| 204 | 2 |
