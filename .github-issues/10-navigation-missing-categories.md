### 描述

导航栏 "magazine" 下拉菜单中的分类与原始网站不一致，缺少多个分类，同时包含原始网站中不存在的分类。

### 复现步骤

1. 打开首页
2. 将鼠标悬停在导航栏的 "magazine" 上
3. 查看下拉菜单中的分类列表

### 期望行为

在原始网站中，"magazine" 下拉菜单包含以下分类：architecture、art、design、technology、video、topics、interviews、readers。

### 实际行为

当前 mock 的 "magazine" 下拉菜单显示：architecture、art、design、interiors、technology、urban environment。缺少 video、topics、interviews、readers 四个分类，同时多出了 interiors 和 urban environment 两个原始网站中不存在的分类。
