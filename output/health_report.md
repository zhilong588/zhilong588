# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-22 06:05:04 |
| 运行耗时 | 359.0s |
| 订阅源总数 | 91 |
| 健康订阅源 | 89 |
| 原始节点 | 97759 |
| 去重后节点 | 30415 |
| TCP 可达 | 3000 |
| 真实可用 | 1710 |
| Verified 输出 | 8 |
| Global 输出 | 300 |
| All 输出 | 30415 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.5 |
| geo | 1.5 |
| tcp | 60.6 |
| probe | 89.2 |
| real_test | 167.3 |
| china_check | 21.1 |
| write_verified | 0.1 |
| generate | 12.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45288 |
| vmess | 31322 |
| shadowsocks | 14801 |
| trojan | 4326 |
| hysteria2 | 1496 |
| http | 183 |
| shadowsocksr | 171 |
| socks | 79 |
| anytls | 38 |
| tuic | 28 |
| hysteria | 27 |

## 评分权重

| 因子 | 权重 |
| --- | --- |
| latency | 20.0 |
| jitter | 15.0 |
| tcp | 10.0 |
| speed | 25.0 |
| fingerprint_resistance | 5.0 |
| protocol_history | 10.0 |
| source_history | 15.0 |

## Top 节点评分

| 评分 | 协议 | 延迟(ms) | 抖动(ms) | 延迟分 | 抖动分 | TCP分 | 协议历史分 | 来源历史分 | 来源 | 服务器 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 100.0 | vless | 6.5 | 1.3 | 20.0 | 14.95 | 8.61 | 9.6 | 15.0 | Au1rxx-base64 | 173.232.201.25 |
| 100.0 | vless | 6.7 | 0.7 | 20.0 | 14.98 | 8.58 | 9.6 | 15.0 | Au1rxx-base64 | 173.232.201.34 |
| 100.0 | vless | 8.1 | 0.3 | 20.0 | 14.99 | 8.61 | 9.6 | 15.0 | Au1rxx-base64 | 173.232.201.52 |
| 100.0 | vless | 8.6 | 4.0 | 20.0 | 14.85 | 10.0 | 9.6 | 15.0 | Au1rxx-base64 | 45.86.50.7 |
| 100.0 | vless | 25.2 | 0.3 | 20.0 | 14.99 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 172.252.128.7 |
| 100.0 | vless | 25.5 | 0.5 | 20.0 | 14.98 | 8.57 | 9.6 | 15.0 | Au1rxx-base64 | 172.252.128.16 |
| 100.0 | vless | 25.6 | 0.7 | 20.0 | 14.97 | 8.57 | 9.6 | 15.0 | Au1rxx-base64 | 45.86.49.7 |
| 100.0 | vless | 25.7 | 1.6 | 20.0 | 14.94 | 8.57 | 9.6 | 15.0 | Au1rxx-base64 | 172.252.128.43 |
| 100.0 | vless | 26.0 | 1.5 | 20.0 | 14.94 | 8.58 | 9.6 | 15.0 | Au1rxx-base64 | 172.252.128.25 |
| 100.0 | vless | 26.2 | 3.4 | 20.0 | 14.87 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 45.86.49.16 |
| 100.0 | vless | 27.0 | 6.0 | 20.0 | 14.77 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 172.252.128.34 |
| 100.0 | vless | 28.1 | 2.4 | 20.0 | 14.91 | 8.57 | 9.6 | 15.0 | Au1rxx-base64 | 167.88.61.61 |
| 100.0 | shadowsocks | 30.8 | 0.6 | 20.0 | 14.98 | 10.0 | 9.7 | 15.0 | mheidari-all | 45.89.173.234 |
| 100.0 | shadowsocks | 31.3 | 0.7 | 20.0 | 14.97 | 10.0 | 9.7 | 15.0 | mheidari-all | 79.110.54.178 |
| 100.0 | vless | 31.3 | 0.4 | 20.0 | 14.99 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 45.43.192.34 |
| 100.0 | vless | 31.4 | 0.3 | 20.0 | 14.99 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 79.110.53.18 |
| 100.0 | vless | 31.4 | 0.4 | 20.0 | 14.98 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 23.238.110.6 |
| 100.0 | vless | 31.5 | 0.2 | 20.0 | 14.99 | 8.56 | 9.6 | 15.0 | Au1rxx-base64 | 45.43.206.70 |
| 100.0 | vless | 31.6 | 1.0 | 20.0 | 14.96 | 8.57 | 9.6 | 15.0 | Au1rxx-base64 | 45.43.192.43 |
| 100.0 | shadowsocks | 31.6 | 0.4 | 20.0 | 14.98 | 10.0 | 9.7 | 15.0 | mheidari-all | 45.43.206.162 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.963 | 542 | 1991 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.945 | 566 | 8275 | prefer |
| mheidari-all | 1.0 | 0.937 | 680 | 17048 | prefer |
| ermaozi | 0.497 | 1.0 | 6 | 510 | observe |
| xiaoji235-airport-v2ray-all | 0.4 | 0.75 | 4 | 6732 | observe |
| tg-oneclickvpnkeys | 0.361 | 1.0 | 3 | 73 | observe |
| ermaozi-get_subscribe | 0.33 | 1.0 | 2 | 471 | observe |
| peasoft-NoMoreWalls | 0.321 | 1.0 | 2 | 248 | observe |
| 0xRadikal-all | 0.255 | None | 0 | 12878 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4916 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1991 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3995 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 14123 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4683 | observe |
| barry-far-vless | 0.255 | None | 0 | 4889 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 92 |
| 204 | all-targets-unavailable | - | 3 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 11 | 8 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
