STUDY_ADVICE = {

        "python": "复习函数、类、文件读写，做 2 个命令行项目。",
        "mysql": "练习增删改查、联表查询、分组统计和索引基础。",
        "sql": "重点练 select、where、join、group by、order by。",
        "linux": "掌握 cd、ls、grep、chmod、ps、端口查看。",
        "git": "掌握 add、commit、branch、merge 和解决冲突。",
        "pytorch": "先学 tensor、Dataset、DataLoader 和训练循环。",
        "机器学习": "先学训练集/测试集、过拟合、评估指标。",
        "join": "重点理解 inner join、left join，以及多表查询场景。",
        "索引": "学习索引原理、最左前缀、覆盖索引和慢查询优化。",
        "事务": "理解 ACID、提交、回滚和隔离级别。",
        "redis": "先学 key-value、缓存穿透、缓存击穿和过期策略。",
    }


def get_advice(skill):
    return STUDY_ADVICE.get(skill, "先查官方文档，做一个小练习项目。")
