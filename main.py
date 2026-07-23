from db import save_to_mysql, show_history,show_detail,delete_record,update_remark,show_statistics
from matcher import analyze_skills,calculate_score
from advice import get_advice
from utils import parse_skills


def main():
    print("简历-JD匹配分析器启动成功")

    
    while True:

     print("\n请选择功能：")
     print("1. 开始一次匹配分析")
     print("2. 查看历史记录")
     print("3. 查看详细分析结果")
     print("4. 删除分析记录")
     print("5. 更新分析记录备注")
     print("6. 查看统计信息")
     print("0. 退出程序")
     
     choice=input("请输入选项：")

     if choice == "1":
         run_analysis()
     elif choice == "2":
         show_history()
     elif choice == "0":
         print("程序已退出。")
         break
     elif choice=="3":
            show_detail()
     elif choice=="4":
            delete_record()
     elif choice=="5":
            update_remark()
     elif choice=="6":
           show_statistics()  
     else:
         print("无效选项，请重新输入。")

    

def run_analysis():
    resume=input("请输入你的简历技能:")
    jd=input("请输入岗位要求:")

    resume_skills=parse_skills(resume)
    jd_skills=parse_skills(jd)

    if len(jd_skills)==0:
        print("岗位要求不能为空")
        return
    
    matched_skills, missing_skills=analyze_skills(resume_skills,jd_skills)
    match_score=calculate_score(matched_skills,jd_skills)

    print("你的技能列表:",resume_skills)
    print("岗位技能列表:",jd_skills)
    print("匹配技能:",matched_skills)
    print("缺失技能:",missing_skills)
    print("匹配度:",match_score,"%")

    print("学习建议:")
    for skill in missing_skills:
        advice=get_advice(skill)
        print(skill,":",advice)

    with open("result.txt","w",encoding="utf-8") as file:
        file.write("简历-JD匹配分析结果\n")
        file.write("你的技能列表:"+str(resume_skills)+"\n")
        file.write("岗位技能列表:"+str(jd_skills)+"\n")
        file.write("匹配技能:"+str(matched_skills)+"\n")
        file.write("缺失技能:"+str(missing_skills)+"\n")
        file.write("匹配度:"+str(match_score)+"%\n")

    print("分析结果已保存到 result.txt 文件中。")
    
    save_to_mysql(resume_skills,jd_skills,matched_skills,missing_skills,match_score)

if __name__ == "__main__":
    main()
    
    