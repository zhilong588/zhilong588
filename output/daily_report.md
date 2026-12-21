# AutoNodes 每日报告

生成时间：2026-12-21 08:03:09

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 90/91 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/86 |
| 原始节点数 | 97370 |
| 去重后节点数 | 29640 |
| TCP 可达数 | 3000 |
| 真测通过数 | 828 |
| verified 输出数 | 6 |
| global 输出数 | 300 |
| all 输出数 | 29640 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 18.7 |
| fetch | 5.6 |
| generate | 9.9 |
| geo | 1.3 |
| probe | 69.5 |
| real_test | 91.8 |
| tcp | 55.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 3 | 3 | 0 | 100.0% |
| shadowsocks | 138 | 135 | 3 | 97.8% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 732 | 689 | 43 | 94.1% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 44 |
| 204:all-targets-unavailable | 5 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4204 |
| TimeoutError | 3336 |
| ConnectionRefusedError | 891 |
| OSError | 354 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 275 | 0.996 | 1992 |
| Surfboard-tg-mixed | 1.0 | prefer | 192 | 0.943 | 8359 |
| mheidari-all | 0.988 | prefer | 390 | 0.91 | 16444 |
| 0xRadikal-all | 0.767 | prefer | 12 | 1.0 | 12657 |
| tg-V2SayFree | 0.401 | observe | 4 | 1.0 | 26 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 7 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| ermaozi | 0.148 | observe | 1 | 0.0 | 0 | 505 |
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
| disable | tg-golestan_vpn | 0.0 | 0 | None | 7 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi | 0.0 | 0 | 1 | 1 |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.91 | 355 | 35 | 390 |
| Surfboard-tg-mixed | 0.943 | 181 | 11 | 192 |
| Au1rxx-base64 | 0.996 | 274 | 1 | 275 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 4 | 0 | 4 |
| 0xRadikal-all | 1.0 | 12 | 0 | 12 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 4.51 | 0 |
| SoliSpirit-all | 14202 | yes | 4.07 | 0 |
| 0xRadikal-all | 12657 | yes | 0.72 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 3.78 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.12 | 0 |
| barry-far-vless | 5102 | yes | 2.75 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 2.9 | 0 |
| Surfboard-tg-vless | 4896 | yes | 3.11 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 1.55 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.98 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 1673 to 828 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vmess | 0.0 |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 44 |
| 204 | 5 |
