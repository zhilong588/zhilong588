# AutoNodes 每日报告

生成时间：2026-12-23 02:26:25

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/91 |
| 清理建议：禁用/降权 | 2/0 |
| 清理建议：优先/观察 | 5/84 |
| 原始节点数 | 95269 |
| 去重后节点数 | 29823 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1776 |
| verified 输出数 | 8 |
| global 输出数 | 300 |
| all 输出数 | 29823 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 23.7 |
| fetch | 8.6 |
| generate | 16.8 |
| geo | 1.5 |
| probe | 97.3 |
| real_test | 168.0 |
| tcp | 60.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 3 | 1 | 75.0% |
| hysteria2 | 14 | 13 | 1 | 92.9% |
| shadowsocks | 1436 | 1365 | 71 | 95.1% |
| socks | 3 | 2 | 1 | 66.7% |
| vless | 405 | 393 | 12 | 97.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 86 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5412 |
| TimeoutError | 3277 |
| ConnectionRefusedError | 817 |
| OSError | 234 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 853 | 0.941 | 16610 |
| Au1rxx-base64 | 1.0 | prefer | 528 | 0.977 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 434 | 0.954 | 7673 |
| Surfboard-tg-vless | 1.0 | prefer | 19 | 1.0 | 4571 |
| 0xRadikal-all | 0.868 | prefer | 15 | 1.0 | 12972 |
| ermaozi-get_subscribe | 0.338 | observe | 4 | 0.75 | 462 |
| ermaozi | 0.332 | observe | 2 | 1.0 | 512 |
| ripaojiedian-freenode | 0.294 | observe | 5 | 0.6 | 22 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4860 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 14 | 0 |
| tg-proxy_kafee | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| tg-Outline_Vpn | 0.025 | observe | 0 | None | 1 | 0 |
| tg-oneclickvpnkeys | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 14 | 连续死亡次数 >= 2 |
| disable | tg-proxy_kafee | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ripaojiedian-freenode | 0.6 | 3 | 2 | 5 |
| ermaozi-get_subscribe | 0.75 | 3 | 1 | 4 |
| mheidari-all | 0.941 | 803 | 50 | 853 |
| Surfboard-tg-mixed | 0.954 | 414 | 20 | 434 |
| Au1rxx-base64 | 0.977 | 516 | 12 | 528 |
| ermaozi | 1.0 | 2 | 0 | 2 |
| 0xRadikal-all | 1.0 | 15 | 0 | 15 |
| Surfboard-tg-vless | 1.0 | 19 | 0 | 19 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16610 | yes | 5.98 | 0 |
| SoliSpirit-all | 14061 | yes | 5.18 | 0 |
| 0xRadikal-all | 12972 | yes | 0.97 | 0 |
| Surfboard-tg-mixed | 7673 | yes | 6.22 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 6.28 | 0 |
| 10ium-ScrapeCategorize-Vless | 4860 | yes | 3.97 | 0 |
| barry-far-vless | 4765 | yes | 4.19 | 0 |
| mahdibland-V2RayAggregator | 4632 | yes | 0.77 | 0 |
| Surfboard-tg-vless | 4571 | yes | 5.38 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 4.65 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 86 |
