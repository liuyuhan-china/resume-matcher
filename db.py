from config import DB_CONFIG
import pymysql





def get_connection():
    return pymysql.connect(**DB_CONFIG)


def save_to_mysql(resume_skills, jd_skills, matched_skills, missing_skills, match_score):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO analysis_result
        (resume_text, jd_text, matched_skills, missing_skills, match_score)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (
                " ".join(resume_skills),
                " ".join(jd_skills),
                " ".join(matched_skills),
                " ".join(missing_skills),
                match_score
            )
        )

        conn.commit()
        cursor.close()
        conn.close()

        print("分析结果已保存到 MySQL")

    except Exception as e:
        print("保存到 MySQL 失败：", e)


def show_history():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        SELECT id, match_score, created_at
        FROM analysis_result
        ORDER BY id DESC
        LIMIT 5
        """

        cursor.execute(sql)
        results = cursor.fetchall()

        print("最近 5 次分析记录：")
        for row in results:
            print("ID：", row[0], "匹配度：", row[1], "时间：", row[2])

        cursor.close()
        conn.close()

    except Exception as e:
        print("查询历史记录失败：", e)

def show_detail():
    try:
        record_id=input("请输入要查找的记录 ID:")

        conn=get_connection()
        cursor=conn.cursor()

        sql="""
        SELECT id, resume_text,jd_text,matched_skills,missing_skills,match_score,created_at,remark
        FROM analysis_result
        WHERE id=%s
        """

        cursor.execute(sql,(record_id,))
        row=cursor.fetchone()

        if row is None:
              print("未找到该记录")
        else:
            print("分析记录详情：")
            print("ID:",row[0])
            print("简历技能:",row[1])
            print("岗位技能:",row[2])
            print("匹配技能:",row[3])
            print("缺失技能:",row[4])
            print("匹配度:",row[5])
            print("时间:",row[6])
            print("备注:",row[7])

        cursor.close()
        conn.close()
    except Exception as e:
        print("查询记录详情失败:",e)

def delete_record():
    record_id=input("请输入要删除的记录 ID:")

    confirm=input("确认删除该记录吗？(y):")
    if confirm.lower()!="y":
        print("删除操作已取消")
        return
    
    conn=get_connection()
    cursor=conn.cursor()

    sql="""
    DELETE FROM analysis_result
    WHERE id=%s
    """

    cursor.execute(sql,(record_id,))
    conn.commit()

    if cursor.rowcount==0:
        
        print("未找到该记录，删除失败")

    else:
        print("记录已删除")

    cursor.close()
    conn.close()

def update_remark():
    record_id=input("请输入要更新的记录 ID:")
    remark=input("请输入备注内容：")


    conn=get_connection()
    cursor=conn.cursor()


    sql="""
    UPDATE analysis_result
    SET remark=%s
    WHERE id=%s
    """
    
    cursor.execute(sql,(remark,record_id))
    conn.commit()

    if cursor.rowcount==0:
        print("未找到该记录，更新失败")
    else:
        print("记录已更新")

    cursor.close()
    conn.close()

def show_statistics():
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    SELECT COUNT(*), AVG(match_score), MAX(match_score), MIN(match_score)
    FROM analysis_result
    """

    cursor.execute(sql)
    row = cursor.fetchone()

    total_count = row[0]
    avg_score = row[1]
    max_score = row[2]
    min_score = row[3]

    print("统计信息：")
    print("总分析次数：", total_count)

    if avg_score is None:
        print("暂无分析记录")
    else:
        print("平均匹配度：", round(float(avg_score), 2), "%")
        print("最高匹配度：", max_score, "%")
        print("最低匹配度：", min_score, "%")

    cursor.close()
    conn.close()
