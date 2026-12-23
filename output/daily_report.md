# AutoNodes 每日报告

生成时间：2026-12-23 02:35:37

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/91 |
| 清理建议：禁用/降权 | 2/0 |
| 清理建议：优先/观察 | 5/84 |
| 原始节点数 | 95392 |
| 去重后节点数 | 29828 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1784 |
| verified 输出数 | 12 |
| global 输出数 | 300 |
| all 输出数 | 29828 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 18.3 |
| fetch | 8.3 |
| generate | 16.7 |
| geo | 1.6 |
| probe | 103.6 |
| real_test | 168.8 |
| tcp | 59.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| http | 3 | 3 | 0 | 100.0% |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 1412 | 1336 | 76 | 94.6% |
| socks | 7 | 6 | 1 | 85.7% |
| vless | 454 | 427 | 27 | 94.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 104 |
| 204:all-targets-unavailable | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4985 |
| TimeoutError | 3345 |
| ConnectionRefusedError | 858 |
| OSError | 242 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 879 | 0.941 | 16610 |
| Au1rxx-base64 | 1.0 | prefer | 519 | 0.958 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 438 | 0.941 | 7673 |
| Surfboard-tg-vless | 0.909 | prefer | 19 | 0.895 | 4571 |
| 0xRadikal-all | 0.868 | prefer | 15 | 1.0 | 12971 |
| ermaozi | 0.497 | observe | 6 | 1.0 | 512 |
| tg-oneclickvpnkeys | 0.403 | observe | 4 | 1.0 | 72 |
| ermaozi-get_subscribe | 0.376 | observe | 3 | 1.0 | 462 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4860 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 14 | 0 |
| tg-proxy_kafee | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 14 | 连续死亡次数 >= 2 |
| disable | tg-proxy_kafee | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ripaojiedian-freenode | 0.5 | 2 | 2 | 4 |
| Surfboard-tg-vless | 0.895 | 17 | 2 | 19 |
| Surfboard-tg-mixed | 0.941 | 412 | 26 | 438 |
| mheidari-all | 0.941 | 827 | 52 | 879 |
| Au1rxx-base64 | 0.958 | 497 | 22 | 519 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| tg-oneclickvpnkeys | 1.0 | 4 | 0 | 4 |
| ermaozi | 1.0 | 6 | 0 | 6 |
| 0xRadikal-all | 1.0 | 15 | 0 | 15 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16610 | yes | 6.98 | 0 |
| SoliSpirit-all | 14061 | yes | 6.43 | 0 |
| 0xRadikal-all | 12971 | yes | 1.0 | 0 |
| Surfboard-tg-mixed | 7673 | yes | 6.0 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.39 | 0 |
| 10ium-ScrapeCategorize-Vless | 4860 | yes | 4.57 | 0 |
| barry-far-vless | 4765 | yes | 0.32 | 0 |
| mahdibland-V2RayAggregator | 4632 | yes | 4.29 | 0 |
| Surfboard-tg-vless | 4571 | yes | 5.75 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 5.52 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 104 |
| 204 | 1 |
