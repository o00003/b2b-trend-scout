# 市场初筛提示词

## 初筛流程（4步）

### Step 4a: 关键词搜索验证

用 Firecrawl 搜索每个需求假设的关键词：

```
工具: mcp__firecrawl__firecrawl_search
参数: query="{需求关键词} wholesale supplier"
       limit=10
       includeDomains=["alibaba.com", "thomasnet.com", "industrynet.com", "made-in-china.com"]
```

**判断标准**：
- 搜索结果>10条 → 市场存在（15-20分）
- 搜索结果5-10条 → 市场可能存在（10-15分）
- 搜索结果<5条 → 市场不确定（5-10分）
- 无结果 → 市场可能不存在（0-5分）

### Step 4b: 多引擎交叉验证

用 multi-search-engine skill 搜索更广范围：

```
搜索: "{需求关键词} B2B market size"
搜索: "{需求关键词} industry forecast 2026"
搜索: "{需求关键词} supplier manufacturer"
```

**判断标准**：
- 多引擎都有结果 → 需求广泛（加分）
- 只Google有结果 → 需求可能只在线上（中性）
- 几乎没有结果 → 需求可能不存在（减分）

### Step 4c: 竞品页面分析

对搜索中发现的头部竞品，用 Firecrawl 抓取关键页面：

```
工具: mcp__firecrawl__firecrawl_scrape
参数: url="{竞品页面URL}"
       formats=["markdown"]
       onlyMainContent=true
```

**提取信息**：
- 产品价格范围
- 主要规格参数
- 客户评价数量和评分
- 认证信息（UL/CE/ISO等）
- 公司背景（规模/年限/出口国家）

### Step 4d: 深度市场分析（可选）

如果 Step 4a-4c 发现市场有潜力但信息不够完整，调用 market-researcher skill：

```
工具: Skill("market-researcher")
参数: "分析{需求关键词}的B2B市场规模、主要玩家、价格趋势、增长预测"
```

## 数据缺口标注

以下情况必须标注"缺数据-需人工验证"：
1. Firecrawl搜索结果<5条
2. 竞品页面无法抓取
3. 价格信息缺失
4. 认证要求不确定
5. 市场规模数据无法获取
6. 供应链可行性未验证

**绝不编造数据。缺什么标什么。**

## 初筛优先级

新手最稳的调用顺序：
1. Firecrawl搜索关键词（最快验证需求存在）
2. multi-search-engine交叉验证（补充广度）
3. Firecrawl抓取头部竞品（看竞争和价格）
4. market-researcher深度分析（只在Top候选上用）

不需要一次用完所有工具。先快速验证需求存在，再深入分析Top候选。
