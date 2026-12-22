# AutoNodes 每日报告

生成时间：2026-12-22 00:39:41

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 89/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 5/85 |
| 原始节点数 | 98567 |
| 去重后节点数 | 30445 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1629 |
| verified 输出数 | 11 |
| global 输出数 | 300 |
| all 输出数 | 30445 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 19.8 |
| fetch | 9.1 |
| generate | 16.9 |
| geo | 1.6 |
| probe | 108.2 |
| real_test | 147.4 |
| tcp | 58.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 3 | 3 | 0 | 100.0% |
| hysteria2 | 13 | 12 | 1 | 92.3% |
| shadowsocks | 1115 | 1083 | 32 | 97.1% |
| socks | 7 | 6 | 1 | 85.7% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 542 | 521 | 21 | 96.1% |
| vmess | 2 | 0 | 2 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 52 |
| 204:all-targets-unavailable | 6 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4037 |
| TimeoutError | 3519 |
| ConnectionRefusedError | 921 |
| OSError | 238 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 699 | 0.95 | 8302 |
| Au1rxx-base64 | 1.0 | prefer | 518 | 0.986 | 1995 |
| mheidari-all | 1.0 | prefer | 419 | 0.967 | 16701 |
| 0xRadikal-all | 1.0 | prefer | 21 | 1.0 | 12928 |
| ermaozi | 0.896 | prefer | 19 | 0.947 | 510 |
| SoliSpirit-all | 0.438 | observe | 3 | 1.0 | 14584 |
| ermaozi-get_subscribe | 0.377 | observe | 3 | 1.0 | 471 |
| tg-oneclickvpnkeys | 0.361 | observe | 3 | 1.0 | 67 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 12 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 6 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 12 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ermaozi | 0.947 | 18 | 1 | 19 |
| Surfboard-tg-mixed | 0.95 | 664 | 35 | 699 |
| mheidari-all | 0.967 | 405 | 14 | 419 |
| Au1rxx-base64 | 0.986 | 511 | 7 | 518 |
| tg-oneclickvpnkeys | 1.0 | 3 | 0 | 3 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| SoliSpirit-all | 1.0 | 3 | 0 | 3 |
| 0xRadikal-all | 1.0 | 21 | 0 | 21 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16701 | yes | 7.77 | 0 |
| SoliSpirit-all | 14584 | yes | 6.81 | 0 |
| 0xRadikal-all | 12928 | yes | 1.11 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 6.31 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.2 | 0 |
| mahdibland-V2RayAggregator | 5175 | yes | 4.8 | 0 |
| barry-far-vless | 5025 | yes | 4.69 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 5.95 | 0 |
| Surfboard-tg-vless | 4814 | yes | 7.1 | 0 |
| MatinGhanbari-all-sub | 3992 | yes | 6.89 | 0 |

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
| test_one_timeout | 52 |
| 204 | 6 |
