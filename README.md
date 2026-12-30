# Godox iT32 X5 自动休眠时间修改

本项目基于 Godox iT32 V1.18 原厂固件，将固件内嵌的 7 款 X5 热靴底座自动休眠时间从约 **30 秒** 延长到约 **5 分钟**。

## 支持型号

- X5N
- X5F
- X5O
- X5C
- X5S
- X5L
- X5Cm_1

## 修改方式

本项目不替换 X5 原厂休眠调用，也不插入休眠钩子，只修改各 X5 原厂休眠函数使用的阈值：

```text
原厂：0x1770（约 30 秒）
修改：0xEA60（约 5 分钟）
```

因此按键、引闪、唤醒和其他主流程保持原厂执行路径。X5F 已通过真机验证，5 分钟版本刷机后按键和引闪正常。

## 文件说明

```text
build_x5_sleep5_threshold.py       # 构建脚本
patch_x5.py                        # X5 型号配置和地址
asm_util.py                        # Thumb 汇编辅助工具
iT32_V1.18.bin                    # 原厂输入固件
iT32_V1.18_sleep5_threshold.bin   # 已构建的 5 分钟固件
```

依赖关系：

```text
build_x5_sleep5_threshold.py
└── patch_x5.py
    └── asm_util.py
```

## 重新构建

要求 Python 3 和可用的 ARM Thumb 汇编环境：

```bash
python3 build_x5_sleep5_threshold.py \
  --stock iT32_V1.18.bin \
  --out iT32_V1.18_sleep5_threshold.bin
```

构建脚本会重新计算 Godox G3 Payload MD5 校验尾。

## 固件校验

当前已验证固件：

```text
文件大小：921640 bytes
Payload MD5：1d1e55169bb01d9bb61d9a94727df6fe
SHA-256：93f57708610fd4eeac2ced81d4889b3a2b385b9cedfe201b9a4d3973c215e489
```

## 致谢

感谢 [fightnvrgp/Godox-iT32-SingleContact](https://github.com/fightnvrgp/Godox-iT32-SingleContact) 项目提供的固件分析、X5 地址配置和补丁工具链参考。

## 风险说明

这是针对 Godox iT32 V1.18 的第三方固件修改，与 Godox 官方无关。刷写第三方固件存在变砖、功能异常或设备损坏风险，请自行承担责任。

刷写前请保存原厂固件，并确认文件校验值。若出现异常，可使用官方工具刷回原厂固件。

原厂固件和修改后的固件仅供个人设备研究和非商业用途使用。
