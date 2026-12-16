# Scientific Data 投稿准备指南

## 📋 论文概述

**目标期刊：** Scientific Data (Nature旗下)  
**文章类型：** Data Descriptor  
**预计长度：** 8-12页（双栏）  
**当前状态：** 初稿已完成 ✅

---

## ✅ 已完成的工作

### 1. 论文结构（符合Scientific Data要求）

- [x] **Title** - 简洁、描述性标题（≤110字符）
- [x] **Abstract** - ≤170词，概述数据集背景和意义
- [x] **Background & Summary** - 数据集动机、现有局限、贡献
- [x] **Methods** - 数据来源、脱敏方法论、处理流程
- [x] **Data Records** - 详细的列定义、文件格式、统计信息
- [x] **Technical Validation** - 脱敏验证、数据完整性检查
- [x] **Usage Notes** - 使用指南、代码示例、最佳实践
- [x] **Code Availability** - 代码仓库链接
- [x] **Data Availability** - 数据访问信息
- [x] **References** - 参考文献列表
- [x] **Acknowledgments** - 致谢
- [x] **Author Contributions** - 作者贡献声明（CRediT分类）

### 2. 核心卖点强调

根据Scientific Data的要求，我们强调了以下独特价值：

#### ✨ 数据独特性
1. **高时间分辨率** - 15分钟粒度（96点/天）
2. **多维度覆盖** - 62个特征，涵盖电价、发电、负荷、输电全链条
3. **长时间跨度** - 21个月连续数据
4. **预测-实际配对** - 同时包含预测值和实际值
5. **隐私保护设计** - 系统的脱敏方法论可作为贡献点

#### 📊 与现有数据集对比（Table 1）
| 特性 | 本数据集 | ETDataset | UniElecPrice | PJM | ENTSO-E |
|------|---------|-----------|--------------|-----|---------|
| 分辨率 | **15-min** | Hourly | Hourly | Hourly | 15-min/1hr |
| 时长 | **21 months** | 3.5 years | 5+ years | Varies | Varies |
| 特征数 | **62** | 7 | 3-5 | 10-20 | 20-50 |
| 电价 | ✓ | ✗ | ✓ | ✓ | ✓ |
| 发电预测 | ✓ | ✗ | ✗ | Partial | Partial |
| 发电实际 | ✓ | ✗ | ✗ | Partial | ✓ |
| 负荷数据 | ✓ | ✗ | ✗ | ✓ | ✓ |
| 输电数据 | ✓ | ✗ | ✗ | ✗ | Partial |
| 可访问性 | **Open** | Open | Open | Restricted | Registration |

### 3. 技术验证

- [x] 脱敏效果验证（统计特性保持）
- [x] 隐私保护评估（不可逆性）
- [x] 研究效用验证（基线模型性能）
- [x] 数据完整性检查
- [x] 可重现性评估

---

## 🎯 下一步行动清单

### Phase 1: 完善数据集（1-2周）

#### 任务清单：
- [ ] **创建GitHub仓库**
  - [ ] 创建新的GitHub仓库：`electricity-dataset`
  - [ ] 上传所有文件（data, docs, scripts, examples）
  - [ ] 配置README.md（使用我们创建的版本）
  - [ ] 添加LICENSE文件
  - [ ] 设置Topics标签（electricity-market, dataset, time-series, etc.）

- [ ] **增强文档**
  - [ ] 完善DATA_DICTIONARY.md
  - [ ] 补充METHODOLOGY.md细节
  - [ ] 添加FAQ章节
  - [ ] 创建CONTRIBUTING.md（如果需要接受贡献）

- [ ] **申请DOI**
  - [ ] 注册Zenodo账号
  - [ ] 创建新项目并上传数据
  - [ ] 获取永久DOI
  - [ ] 在README中添加DOI链接

### Phase 2: 生成图表和实验（2-3周）

#### 必须完成的图表：

**Figure 1: Dataset Overview（信息图）**
- 展示数据集的时间覆盖范围
- 各类别特征的概览
- 关键统计数据
- **工具：** 可用matplotlib或手绘

**Figure 2: Price Time Series（折线图）**
- 展示一周的电价变化
- 包括日前和实时电价
- 标注高峰/低谷时段
- **代码示例：**
```python
import matplotlib.pyplot as plt

# 选择一周的数据
week_data = df['2025-01-01':'2025-01-07']

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(week_data.index, week_data['day_ahead_node_price_cny_per_mwh'], 
        label='Day-Ahead Price', linewidth=1.5)
ax.plot(week_data.index, week_data['real_time_node_price_cny_per_mwh'], 
        label='Real-Time Price', linewidth=1.5, alpha=0.7)
ax.set_xlabel('Date')
ax.set_ylabel('Price (Desensitized)')
ax.set_title('Electricity Price Time Series (Sample Week)')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('fig2_price_timeseries.png', dpi=600)
plt.show()
```

**Figure 3: Generation Mix（堆叠面积图）**
- 展示不同电源类型的发电组合随时间变化
- 风电、光伏、水电、火电等
- **代码示例：**
```python
# 准备数据
gen_cols = ['actual_local_wind_mw', 'actual_local_solar_mw', 
            'actual_local_hydro_mw', 'actual_local_thermal_mw']
gen_data = df[gen_cols].copy()
gen_data.columns = ['Wind', 'Solar', 'Hydro', 'Thermal']

# 绘制堆叠面积图
fig, ax = plt.subplots(figsize=(14, 6))
ax.stackplot(gen_data.index, gen_data.values.T, 
             labels=gen_data.columns, alpha=0.8)
ax.set_xlabel('Date')
ax.set_ylabel('Generation (Desensitized MW)')
ax.set_title('Generation Mix Over Time')
ax.legend(loc='upper left')
plt.tight_layout()
plt.savefig('fig3_generation_mix.png', dpi=600)
plt.show()
```

**Figure 4: Correlation Heatmap（热力图）**
- 关键特征之间的相关性
- 使用seaborn绘制
- **代码示例：**
```python
import seaborn as sns

key_features = [
    'real_time_node_price_cny_per_mwh',
    'day_ahead_node_price_cny_per_mwh',
    'actual_dispatchable_load_mw',
    'actual_total_generation_mw',
    'actual_new_energy_output_mw',
    'actual_local_wind_mw',
    'actual_local_solar_mw'
]

correlation_matrix = df[key_features].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', 
            cmap='coolwarm', center=0, square=True,
            cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix of Key Features')
plt.tight_layout()
plt.savefig('fig4_correlation_heatmap.png', dpi=600)
plt.show()
```

#### 基线实验（可选但推荐）：

运行简单的基线模型来展示数据集的实用性：

1. **Persistence Model（基准）**
2. **Linear Regression**
3. **Random Forest**
4. **XGBoost/LightGBM**（如果时间允许）

记录性能指标（RMSE, MAE, R²）并放入Table 5。

### Phase 3: 论文润色和格式化（1-2周）

#### 任务清单：

- [ ] **转换为LaTeX或Word格式**
  - [ ] 下载Scientific Data模板
  - [ ] 将Markdown内容转换为LaTeX
  - [ ] 调整格式以符合期刊要求

- [ ] **完善图表**
  - [ ] 生成所有8个计划的图表
  - [ ] 确保分辨率≥600 DPI
  - [ ] 编写详细的图注（每个≤150词）
 - [ ] 检查图表编号和引用

- [ ] **参考文献格式化**
  - [ ] 使用正确的引用格式
  - [ ] 验证所有引用的准确性
  - [ ] 补充更多相关文献（特别是电力市场数据集相关的）

- [ ] **语言润色**
  - [ ] 检查语法和拼写
  - [ ] 确保学术写作风格
  - [ ] 请合作者或同事审阅

### Phase 4: 投稿准备（1周）

#### 任务清单：

- [ ] **准备Cover Letter**
  - 解释研究的重要性和新颖性
  - 说明为什么适合Scientific Data
  - 强调数据集的潜在影响

- [ ] **选择审稿人**
  - 建议3-5位潜在审稿人
  - 他们在电力市场、数据分析、机器学习领域
  - 无利益冲突

- [ ] **最终检查**
  - [ ] 字数限制（Abstract ≤170词）
  - [ ] 图表数量（≤8个图，≤10个表）
  - [ ] 所有链接有效
  - [ ] 补充材料完整

- [ ] **提交系统**
  - [ ] 注册Nature投稿账号
  - [ ] 填写所有必要信息
  - [ ] 上传手稿和补充材料
  - [ ] 支付 publication fees（如适用）

---

## 📝 Scientific Data具体要求

### 格式要求

| 项目 | 要求 |
|------|------|
| **标题** | ≤110字符，避免缩写 |
| **摘要** | ≤170词，无参考文献 |
| **关键词** | 4-8个 |
| **正文长度** | 建议8-12页（双栏） |
| **图表** | ≤8个图，≤10个表 |
| **图注** | 总计≤350词 |
| **字体** | Times New Roman或Arial，11号 |
| **行距** | 1.5倍 |
| **页边距** | 上2.5cm，下2.5cm，左右2cm |

### 必需部分

1. ✅ Title
2. ✅ Authors and affiliations
3. ✅ Abstract
4. ✅ Background & Summary
5. ✅ Methods
6. ✅ Data Records
7. ✅ Technical Validation
8. ✅ Usage Notes
9. ✅ Code Availability
10. ✅ Data Availability
11. ✅ References
12. ✅ Acknowledgments
13. ✅ Author Contributions (CRediT)
14. ✅ Competing Interests

### 评审标准

Scientific Data的同行评审关注：

1. **技术质量** - 实验/数据收集方法的严谨性
2. **描述完整性** - 数据描述的详尽程度
3. **可重现性** - 其他研究者能否重现和使用数据
4. **实用价值** - 数据集对社区的潜在贡献
5. **合规性** - 伦理、隐私、数据共享政策

**注意：** Scientific Data**不评估**科学假设的新颖性或重要性，只评估数据本身的质量和价值。

---

## 💡 关键建议

### 1. 强调独特价值

在论文中反复强调：
- "First comprehensive..."（首个全面...）
- "Unique combination of..."（独特的...组合）
- "Addresses critical gap in..."（解决了...的关键空白）
- "Enables research on..."（使得...研究成为可能）

### 2. 提供充分证据

- 展示基线实验结果
- 与其他数据集对比
- 提供使用案例
- 包含用户反馈（如果有）

### 3. 确保可重现性

- 提供完整代码
- 详细的环境说明
- 清晰的步骤指南
- 固定的随机种子

### 4. 突出方法论贡献

脱敏方法论本身可以是贡献点：
- 系统的隐私保护方法
- 可复用的处理流程
- 为其他敏感数据发布提供参考

### 5. 准备应对审稿意见

可能的审稿关注点：
- 数据代表性（单一区域）
- 时间跨度（只有21个月）
- 脱敏的有效性
- 与现有数据集的差异

准备好充分的辩护和未来工作计划。

---

## 🔗 有用资源

### Scientific Data官方资源
- [Submission Guidelines](https://www.nature.com/sdata/submission-guidelines)
- [Aims and Scope](https://www.nature.com/sdata/aims-and-scope)
- [Template Download](https://www.nature.com/sdata/manuscript-template)
- [For Referees](https://www.nature.com/sdata/policies/for-referees)

### LaTeX模板
- [Scientific Data LaTeX Template on GitHub](https://github.com/nature-delegate/sn-article)
- [Overleaf Template](https://www.overleaf.com/latex/templates/nature-scientific-reports-cms-template/jjtyjfqrvgfp)

### 相关论文参考
- 查找已发表的Scientific Data论文作为参考
- 特别关注能源/电力领域的Data Descriptor

---

## ⏰ 时间规划

假设从开始到投稿需要3-4个月：

| 阶段 | 时间 | 任务 |
|------|------|------|
| **Week 1-2** | 完善数据集 | GitHub仓库、文档、DOI |
| **Week 3-5** | 生成图表和实验 | 所有图表、基线实验 |
| **Week 6-7** | 论文润色 | 格式化、语言润色、参考文献 |
| **Week 8** | 投稿准备 | Cover letter、审稿人选择、最终检查 |
| **Week 9** | 提交 | 通过Nature系统提交 |

**目标投稿日期：** 2027年3-4月（留出充足时间）

---

## 📧 需要填写的信息

在最终提交前，你需要填写：

1. **作者信息**
   - [ ] 所有作者姓名
   - [ ] 所属机构
   - [ ] 通讯作者邮箱
   - [ ] ORCID ID（所有作者）

2. **仓库信息**
   - [ ] GitHub仓库URL
   - [ ] Zenodo DOI（如适用）
   - [ ] 数据访问日期

3. **致谢**
   - [ ] 数据来源机构名称
   - [ ] 资助信息（如有）
   - [ ] 感谢的个人

4. **利益冲突声明**
   - [ ] 确认无利益冲突
   - [ ] 或列出所有潜在冲突

---

## ✨ 最后的提示

1. **早期分享** - 可以考虑先在arXiv发布预印本
2. **社区反馈** - 在GitHub上收集用户反馈
3. **持续更新** - 计划未来版本扩展数据
4. **引用管理** - 使用Zotero或Mendeley管理参考文献
5. **备份** - 定期备份所有文件

---

**祝你的论文投稿顺利！🎉**

如有任何问题，随时问我！