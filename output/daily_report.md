# AutoNodes 每日报告

生成时间：2026-12-21 09:05:22

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/87 |
| 原始节点数 | 97283 |
| 去重后节点数 | 29661 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1619 |
| verified 输出数 | 6 |
| global 输出数 | 300 |
| all 输出数 | 29661 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 17.9 |
| fetch | 10.1 |
| generate | 16.2 |
| geo | 1.6 |
| probe | 100.3 |
| real_test | 150.3 |
| tcp | 61.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 9 | 9 | 0 | 100.0% |
| shadowsocks | 1278 | 1227 | 51 | 96.0% |
| vless | 393 | 383 | 10 | 97.5% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 62 |
| 204:all-targets-unavailable | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4462 |
| TimeoutError | 3373 |
| ConnectionRefusedError | 865 |
| OSError | 242 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 630 | 0.957 | 16444 |
| Surfboard-tg-mixed | 1.0 | prefer | 540 | 0.95 | 8302 |
| Au1rxx-base64 | 1.0 | prefer | 498 | 0.984 | 1992 |
| 0xRadikal-all | 0.557 | observe | 6 | 1.0 | 12723 |
| tg-V2SayFree | 0.401 | observe | 4 | 1.0 | 26 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 8 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 8 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-mixed | 0.95 | 513 | 27 | 540 |
| mheidari-all | 0.957 | 603 | 27 | 630 |
| Au1rxx-base64 | 0.984 | 490 | 8 | 498 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 4 | 0 | 4 |
| 0xRadikal-all | 1.0 | 6 | 0 | 6 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 6.8 | 0 |
| SoliSpirit-all | 14194 | yes | 6.26 | 0 |
| 0xRadikal-all | 12723 | yes | 1.18 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 5.55 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.84 | 0 |
| barry-far-vless | 5102 | yes | 4.93 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 5.23 | 0 |
| Surfboard-tg-vless | 4814 | yes | 5.78 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 3.91 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.7 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vmess | 0.0 |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 62 |
| 204 | 1 |
