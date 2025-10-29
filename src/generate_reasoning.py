import json
import time

from utils.connection_db import connection_db
from prompt import prompt_generate_reasoning, prompt_with_reasoning, prompt_generate_reasoning_bird, \
    prompt_with_reasoning_bird
from utils.connection_openai import chat_completions3, chat_completions4omini
from utils.measure_execution_result import verify_sql
from utils.get_schema import get_schema


# def get_schema(db):
#     table_names = db.get_usable_table_names()
#     column_namse = []
#     table_schema = ''
#     foreign_key = None
#     columns_sql = "SELECT name FROM pragma_table_info('{table_name}')"
#     referces_info = ''
#     references_sql = "PRAGMA foreign_key_list('{table_name}')"
#     for i in range(len(table_names)):
#         table_name = table_names[i]
#         referces = db.run(references_sql.format(table_name=table_name))
#         if len(referces) != 0:
#             referces_list = eval(referces)
#             foreign_key = "### Foreign key information of SQLite tables, used for table joins:\n#\n{referces_info}#"
#             for referce in referces_list:
#                 # print(referce)
#                 referces_info += '# '+ table_name + '(' + referce[3] + ') REFERENCES ' + referce[2] + '(' + referce[4] + ')\n'
#         column = db.run(columns_sql.format(table_name=table_name))
#         # print("coulum:", column)
#         columns_list = eval(column)
#         table_info = '# ' + table_name+'(' + ", ".join([col[0] for col in columns_list]) + ')\n'
#         table_schema += table_info
#     # print("table_names:", table_names)
#     table_schema = table_schema[:-1]
#     # print("table_schema:", table_schema)
#     # print("referces_info:", referces_info)
#     if foreign_key is not None:
#         foreign_key = foreign_key.format(referces_info=referces_info)
#     # print("foreign_key:", foreign_key)
#     # print("-------------------")
#
#     return table_schema, foreign_key


def gen_reasoning(prompt):
    # print(prompt)
    answer = ''
    answer = chat_completions4omini(prompt)
    return answer


def gen_sql(prompt):
    # answer = chat_completions3(prompt)
    answer = chat_completions4omini(prompt)
    return answer


# def verify_sql(db_path, gold_sql, pre_sql):
#     sql_list = pre_sql.split('\n')
#     if sql_list[0].startswith('```'):
#         sql_list.pop(0)
#     if sql_list[len(sql_list) - 1].startswith('```'):
#         sql_list.pop(len(sql_list) - 1)
#
#
#     new_sql = ' '.join(sql_list)
#     if gold_sql[-1] == ';':
#         gold_sql = gold_sql[:-1]
#     if new_sql[-1] == ';':
#         new_sql = new_sql[:-1]
#
#     new_sql = new_sql.replace("\"", "\'")
#     new_sql = new_sql.replace("```", "")
#     sim_gold_sql = gold_sql.replace(' ', '').lower()
#     sim_new_sql = new_sql.replace(' ', '').lower()
#
#     if sim_gold_sql == sim_new_sql:
#
#         return True
#     db = connection_db(db_path)
#     gold_res = db.run_no_throw(gold_sql)
#     pre_res = db.run_no_throw(new_sql)
#
#
#
#     if len(gold_res) == 0 and len(pre_res) == 0:
#         return True
#     elif len(gold_res) != 0 and len(pre_res) != 0:
#         if gold_res.split('\n')[0].startswith('Error'):
#             return True
#         if pre_res.split('\n')[0].startswith('Error'):
#             return False
#         gold_res = eval(gold_res)
#         pre_res = eval(pre_res)
#         if len(gold_res) == len(pre_res):
#             for gr in gold_res:
#                 if gr not in pre_res:
#                     return False
#             return True
#         else:
#             return False
#     else:
#         return False


if __name__ == '__main__':
    # spider_reasoning_path = r'../data/reasoning/spider_reasoning.json'
    # db_path = r'F:\DocumentFile\data\NLP\NL2SQL\spider\database\{db_id}\{db_id}.sqlite'

    bird_path = r'../data/bird/train/train.json'
    db_path = r'F:\DocumentFile\data\NLP\NL2SQL\BIRD-SQL\train\train\train_databases\train_databases\{db_id}\{db_id}.sqlite'


    with open(bird_path, 'r', encoding='utf-8') as f:
        bird_reasoning_data = json.load(f)
    db_id = ''
    table_schema = ''
    foreign_key = None
    start_time = time.time()
    result_list = []
    for i in range(len(bird_reasoning_data)):
        dict = {}
        print("{}/{}".format(i, len(bird_reasoning_data)))
        data = bird_reasoning_data[i]
        question = data['question']
        query = data['SQL']
        evidence = data['evidence']
        if db_id != data['db_id']:
            db_id = data['db_id']
            db = connection_db(db_path.format(db_id=db_id))
            table_schema, foreign_key = get_schema(db)

        prompt = prompt_generate_reasoning_bird.format(table_schema=table_schema, foreign_key=foreign_key if foreign_key is not None else "",
                                                      evidence=evidence, question=question, query=query)

        # print(prompt)
        reasoning = gen_reasoning(prompt)
        # print("reasoning:", reasoning)
        #
        gen_sql_prompt = prompt_with_reasoning_bird.format(table_schema=table_schema, foreign_key=foreign_key if foreign_key is not None else "",
                                                    evidence=evidence, question=question, reasoning=reasoning)
        # print(gen_sql_prompt)
        sql = gen_sql(gen_sql_prompt)

        # print("sql:", sql)
        # # print(repr(sql))
        isequal, error_message = verify_sql(db_path.format(db_id=db_id), query, sql)
    # print("isequal:", isequal)
        dict['db_id'] = db_id
        dict['question'] = question
        dict['choice_reasoning'] = reasoning
        dict['reject_reasoning'] = ""
        dict['gold_query'] = query
        dict['pre_query'] = sql
        dict['isequal'] = isequal
        dict['evidence'] = evidence
        result_list.append(dict)
        if i % 10 == 9:
            with open('../data/reasoning/bird_reasoning_v2.json', 'a', encoding='utf-8') as f:
                json_data = json.dumps(result_list, ensure_ascii=False, indent=4)
                f.write(json_data)
            result_list.clear()
            # break
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"程序运行耗时: {elapsed_time} 秒")

    with open('../data/reasoning/bird_reasoning_v2.json', 'a', encoding='utf-8') as f:
        json_data = json.dumps(result_list, ensure_ascii=False, indent=4)
        f.write(json_data)





