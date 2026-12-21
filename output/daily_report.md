# AutoNodes 每日报告

生成时间：2026-12-21 18:38:32

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 5/85 |
| 原始节点数 | 98268 |
| 去重后节点数 | 30114 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1553 |
| verified 输出数 | 10 |
| global 输出数 | 300 |
| all 输出数 | 30114 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 20.1 |
| fetch | 12.5 |
| generate | 17.0 |
| geo | 1.6 |
| probe | 108.0 |
| real_test | 172.7 |
| tcp | 58.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 3 | 1 | 75.0% |
| http | 4 | 4 | 0 | 100.0% |
| hysteria2 | 11 | 11 | 0 | 100.0% |
| shadowsocks | 1284 | 1208 | 76 | 94.1% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 4 | 4 | 0 | 100.0% |
| vless | 350 | 322 | 28 | 92.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 103 |
| 204:all-targets-unavailable | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4722 |
| TimeoutError | 3354 |
| ConnectionRefusedError | 879 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 499 | 0.956 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 469 | 0.951 | 8302 |
| mheidari-all | 0.987 | prefer | 630 | 0.908 | 17165 |
| SoliSpirit-all | 0.921 | prefer | 18 | 0.944 | 14391 |
| ermaozi | 0.776 | prefer | 14 | 1.0 | 531 |
| peasoft-NoMoreWalls | 0.56 | observe | 8 | 1.0 | 265 |
| 0xRadikal-all | 0.557 | observe | 6 | 1.0 | 12800 |
| tg-LonUp_M | 0.445 | observe | 5 | 1.0 | 144 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| tg-oneclickvpnkeys | 0.361 | observe | 3 | 1.0 | 67 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 11 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 4 |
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
| disable | tg-golestan_vpn | 0.0 | 0 | None | 11 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| mheidari-all | 0.908 | 572 | 58 | 630 |
| SoliSpirit-all | 0.944 | 17 | 1 | 18 |
| Surfboard-tg-mixed | 0.951 | 446 | 23 | 469 |
| Au1rxx-base64 | 0.956 | 477 | 22 | 499 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |
| tg-oneclickvpnkeys | 1.0 | 3 | 0 | 3 |
| tg-LonUp_M | 1.0 | 5 | 0 | 5 |
| 0xRadikal-all | 1.0 | 6 | 0 | 6 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17165 | yes | 7.35 | 0 |
| SoliSpirit-all | 14391 | yes | 6.42 | 0 |
| 0xRadikal-all | 12800 | yes | 0.98 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 6.69 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.65 | 0 |
| barry-far-vless | 5018 | yes | 3.35 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 4.86 | 0 |
| Surfboard-tg-vless | 4814 | yes | 5.87 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 1.09 | 0 |
| MatinGhanbari-all-sub | 3990 | yes | 5.95 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 103 |
| 204 | 2 |
