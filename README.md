# 这是一个- JD匹配分析器

这是一个基于python和mysql的命令行项目，用于分析用户简历技能和岗位JD要求的匹配情况

## 项目功能

- 输入简历技能和岗位要求
- 自动分析匹配技能
- 自动分析缺失技能
- 计算岗位的匹配度
- 根据缺失的技能生成学习建议
- 保存分析结果到txt文件
- 保存分析结果到mysql
- 查看历史记录
- 查看单条记录详情
- 删除历史记录
- 修改记录备注
- 统计平均匹配度，最高匹配度，最低匹配度

## 技术栈

- python
- mysql
- pymysql


## 项目结构 

····text
resume_matcher/
├── main.py       # 程序入口，负责菜单和主流程
├── db.py         # 数据库增删改查
├── matcher.py    # 技能匹配和评分
├── advice.py     # 学习建议
├── utils.py      # 输入解析
├── result.txt    # 最近一次分析结果
└── README.md     # 项目说明

## 数据库表

```sql
CREATE TABLE analysis_result (
    id INT AUTO_INCREMENT PRIMARY KEY,
    resume_text TEXT NOT NULL,
    jd_text TEXT NOT NULL,
    matched_skills TEXT NOT NULL,
    missing_skills TEXT NOT NULL,
    match_score DECIMAL(5,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    remark TEXT
);

## 运行方式
pip install pymysql

## 运行项目

python main.py

## 菜单功能
1. 开始一次匹配分析
2. 查看历史记录
3. 查看详细分析结果
4. 删除一条历史记录
5. 修改记录备注
6. 查看统计信息
0. 退出程序

## 学习收获
通过这个项目，我练习了：
Python 函数拆分
列表和字典
文件读写
MySQL 建表
SQL 的增删改查
PyMySQL 操作数据库
项目模块化设计



