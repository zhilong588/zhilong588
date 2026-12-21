# AutoNodes 每日报告

生成时间：2026-12-21 06:42:16

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84414 |
| 去重后节点数 | 29567 |
| TCP 可达数 | 3000 |
| 真测通过数 | 825 |
| verified 输出数 | 75 |
| global 输出数 | 300 |
| all 输出数 | 29567 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 40.3 |
| fetch | 8.6 |
| generate | 15.4 |
| geo | 1.7 |
| probe | 106.5 |
| real_test | 92.8 |
| tcp | 57.7 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 10 | 10 | 0 | 100.0% |
| shadowsocks | 150 | 147 | 3 | 98.0% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 720 | 666 | 54 | 92.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 55 |
| 204:all-targets-unavailable | 3 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4358 |
| TimeoutError | 3394 |
| ConnectionRefusedError | 879 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 234 | 0.979 | 1992 |
| Surfboard-tg-mixed | 1.0 | prefer | 207 | 0.932 | 8359 |
| mheidari-all | 0.991 | prefer | 437 | 0.913 | 16444 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| ermaozi | 0.275 | observe | 1 | 1.0 | 505 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1992 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 5 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 5 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.913 | 399 | 38 | 437 |
| Surfboard-tg-mixed | 0.932 | 193 | 14 | 207 |
| Au1rxx-base64 | 0.979 | 229 | 5 | 234 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 6.47 | 0 |
| SoliSpirit-all | 13990 | yes | 4.6 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 5.93 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.1 | 0 |
| barry-far-vless | 5100 | yes | 5.3 | 0 |
| Surfboard-tg-vless | 4896 | yes | 5.53 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 5.0 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 4.69 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 5.61 | 0 |
| Au1rxx-base64 | 1992 | yes | 2.82 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 55 |
| 204 | 3 |
