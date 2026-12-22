# AutoNodes 每日报告

生成时间：2026-12-22 06:05:31

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 89/91 |
| 清理建议：禁用/降权 | 2/0 |
| 清理建议：优先/观察 | 3/86 |
| 原始节点数 | 97759 |
| 去重后节点数 | 30415 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1710 |
| verified 输出数 | 8 |
| global 输出数 | 300 |
| all 输出数 | 30415 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 21.1 |
| fetch | 6.5 |
| generate | 12.9 |
| geo | 1.5 |
| probe | 89.2 |
| real_test | 167.3 |
| tcp | 60.6 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 3 | 3 | 0 | 100.0% |
| hysteria2 | 14 | 13 | 1 | 92.9% |
| shadowsocks | 1361 | 1291 | 70 | 94.9% |
| socks | 7 | 6 | 1 | 85.7% |
| vless | 417 | 395 | 22 | 94.7% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 92 |
| 204:all-targets-unavailable | 3 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4645 |
| TimeoutError | 3432 |
| ConnectionRefusedError | 879 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 680 | 0.937 | 17048 |
| Surfboard-tg-mixed | 1.0 | prefer | 566 | 0.945 | 8275 |
| Au1rxx-base64 | 1.0 | prefer | 542 | 0.963 | 1991 |
| ermaozi | 0.497 | observe | 6 | 1.0 | 510 |
| xiaoji235-airport-v2ray-all | 0.4 | observe | 4 | 0.75 | 6732 |
| tg-oneclickvpnkeys | 0.361 | observe | 3 | 1.0 | 73 |
| ermaozi-get_subscribe | 0.33 | observe | 2 | 1.0 | 471 |
| peasoft-NoMoreWalls | 0.321 | observe | 2 | 1.0 | 248 |
| 0xRadikal-all | 0.255 | observe | 0 | None | 12878 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 13 | 0 |
| tg-proxy_kafee | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 13 | 连续死亡次数 >= 2 |
| disable | tg-proxy_kafee | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.75 | 3 | 1 | 4 |
| mheidari-all | 0.937 | 637 | 43 | 680 |
| Surfboard-tg-mixed | 0.945 | 535 | 31 | 566 |
| Au1rxx-base64 | 0.963 | 522 | 20 | 542 |
| peasoft-NoMoreWalls | 1.0 | 2 | 0 | 2 |
| ermaozi-get_subscribe | 1.0 | 2 | 0 | 2 |
| tg-oneclickvpnkeys | 1.0 | 3 | 0 | 3 |
| ermaozi | 1.0 | 6 | 0 | 6 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17048 | yes | 5.28 | 0 |
| SoliSpirit-all | 14123 | yes | 4.25 | 0 |
| 0xRadikal-all | 12878 | yes | 0.77 | 0 |
| Surfboard-tg-mixed | 8275 | yes | 3.9 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.17 | 0 |
| mahdibland-V2RayAggregator | 5175 | yes | 3.09 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 3.34 | 0 |
| barry-far-vless | 4889 | yes | 3.47 | 0 |
| Surfboard-tg-vless | 4683 | yes | 3.72 | 0 |
| MatinGhanbari-all-sub | 3995 | yes | 3.57 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vmess | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 92 |
| 204 | 3 |
