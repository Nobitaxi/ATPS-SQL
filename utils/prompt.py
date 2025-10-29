
# 生成sql template
prompt_rag_template = '''
### Answer the question by SQL Template only, with no explanation.
### {template_note}
### Some examples of questions and their corresponding SQL templates  are provided based on similar question:
#{demonstration}#

### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL template:
'''


# # 借助sql template得到SQL
prompt_generate_sql_with_template = '''
### Please generate a complete, executable SQL query based on the given SQL template with no explanation.
### SQL template: {sql_temlate}
### SQL:
'''

# 普通的Few-shot SQL生成
prompt_rag_sql = '''
### Answer the question by SQLite SQL query only and with no explanation.
### Some examples of questions and their corresponding SQL queries are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL: 
'''


prompt_rag_sql_refine = '''
### Answer the question by SQLite SQL query only and with no explanation.
### Some examples of questions and their corresponding SQL queries are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### SQL: 
'''

prompt_sql = '''
### Answer the question by SQLite SQL query only and with no explanation.
### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL: 
'''


prompt_sql_bird = '''
### Using valid SQLite and understading External Knowledge, answer the following questions for the tables provided above and with no explanation.
### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### External Knowledge: {evidence}
### SQL: 
'''


prompt_sql_pre_constrain = '''
### Answer the question by SQLite SQL query only and with no explanation.
### Make sure that:
1 - COUNT(*) should not be included in the SELECT statement, when it is only needed in the ORDER BY clause.
2 - Avoid using "IN", "OR", and "LEFT JOIN" to prevent extra results in SQL queries    
### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### SQL: 
'''



prompt_generate_reasoning = '''
### Provide a detailed reasoning process that explains how the SQL query could be logically derived from the database schema and the question.
### Focus solely on the provided SQL query without introducing any additional logic or SQL elements that are not part of the SQL query itself.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL: {query}
### Reasoning: 
'''


prompt_generate_reasoning_bird = '''
### Provide a detailed reasoning process that explains how the SQL query could be logically derived from the database schema, external knowledge and the question.
### Focus solely on the provided SQL query without introducing any additional logic or SQL elements that are not part of the SQL query itself.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### External Knowledge: {evidence}
### SQL: {query}
### Reasoning: 
'''

# 借助推理进行SQL生成
prompt_with_reasoning = '''
### Based on the given database schemas and question, follow the reasoning process to generate only SQL query with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### Reasoning: {reasoning}
### The final SQL is: 
'''


prompt_with_reasoning_dc = '''
### Based on the given database schemas and question, follow the reasoning process to generate only SQL query with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### Reasoning: {reasoning}
### The final SQL is: 
'''

prompt_with_reasoning_dc_bird = '''
### Based on the given database schemas, external knowledge and question, follow the reasoning process to generate only SQL query with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### External Knowledge: {evidence}
### Reasoning: {reasoning}
### The final SQL is: 
'''


prompt_with_reasoning_bird = '''
### Based on the given database schemas, external knowledge and question, follow the reasoning process to generate only SQL query with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### External Knowledge: {evidence}
### Reasoning: {reasoning}
### The final SQL is: 
'''


prompt_with_reasoning_pre_constrain = '''
### Based on the given database schemas and question, follow the reasoning process to generate only SQL query with no explanation.
### Make sure that:
1 - Follows each step of the reasoning precisely.
2 - The order of the columns in select should be consistent with the order in the question
3 - COUNT(*) should not be included in the SELECT statement, when it is only needed in the ORDER BY clause.
4 - Avoid using `DISTINCT` unless explicitly required by the reasoning process for filtering unique values.
5 - Avoid using `LEFT JOIN` unless explicitly required by the reasoning process for joining conditions.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### Reasoning: {reasoning}
### The final SQL is: 
'''

# rag生成推理
prompt_rag_reasoning = '''
### Provide the reasoning process for answering the question.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### Reasoning: 
'''

prompt_rag_reasoning_three = '''
### Provide the reasoning process for answering the question.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}

You need to provide three complete sets of reasoning processes.Your answer should strictly follow the following json format:
[
    {{"First set of reasoning": ""}},
    {{"Second set of reasoning": ""}},
    {{"Third set of reasoning": ""}} 
]
### Your Answer: 
'''


# 训练集question去语义化
prompt_question_de_semantization = '''
### Based on the question and its corresponding SQL query,identify all the parts of the question that may map to a database schema, such as table names, table columns, and conditional values.Replace these parts with "<mask>" uniformly
### Just return the replaced question, nothing else is needed.
### Question: {question}
### SQL: {sql}
### Replaced Question: 
'''

# 测试集question去语义化
prompt_test_de_semantization = '''
### Based on the database schema and question,identify all the parts of the question that may map to a database schema, such as table names, table columns, and conditional values.Replace these parts with "<mask>" uniformly
### Just return the replaced question, nothing else is needed.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### Replaced Question: 
'''










rag_shot = '''
### Sqlite SQL tables, with their properties:
#
{retrieval_table_schema}
#
{retrieval_foreign_key}
# Question: {retrieval_question}
# SQL: {retrieval_sql}
'''

template_rag_shot = '''
### Sqlite SQL tables, with their properties:
#
{retrieval_table_schema}
#
{retrieval_foreign_key}
# Question: {retrieval_question}
# SQL template: {retrieval_sql_template}
'''

reasoning_rag_shot = '''
### Sqlite SQL tables, with their properties:
#
{retrieval_table_schema}
#
{retrieval_foreign_key}
# Question: {retrieval_question}
# Reasoning: {retrieval_reasoning}
'''

bird_reasoning_rag_shot = '''
### Sqlite SQL tables, with their properties:
#
{retrieval_table_schema}
#
{retrieval_foreign_key}
# Question: {retrieval_question}
# External Knowledge: {retrieval_evidence}
# Reasoning: {retrieval_reasoning}
'''


prompt_cot_1 = '''
### Answer the question by SQLite SQL query.
### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL: Let's think step by step
'''

prompt_cot_2 = '''
### Answer the question by SQLite SQL query only and with no explanation..
### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### SQL: Let's think step by step
{cot}
### The finally SQL is: 
'''


prompt_rag_reasoning_refine = '''
### Provide the reasoning process for answering the question.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### Reasoning: 
'''

prompt_rag_reasoning_refine_bird = '''
### Please understand external knowledge and provide the reasoning process for answering questions.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### External Knowledge: {evidence}
### Reasoning: 
'''

prompt_rag_reasoning_refine_three = '''
### Provide the reasoning process for answering the question.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}

You need to provide three complete sets of reasoning processes.Your answer should strictly follow the following json format:
[
    {{"First set of reasoning": ""}},
    {{"Second set of reasoning": ""}},
    {{"Third set of reasoning": ""}} 
]
### Your Answer: 
'''


prompt_with_reasoning_refine = '''
### Based on the given database schemas and question, follow the reasoning process to generate only SQL query with no explanation.
### Make sure that:
1 - Follows each step of the reasoning precisely.
2 - The order of the columns in select should be consistent with the order in the question
3 - COUNT(*) should not be included in the SELECT statement, when it is only needed in the ORDER BY clause.
4 - Avoid using `DISTINCT` unless explicitly required by the reasoning process for filtering unique values.
5 - Avoid using `LEFT JOIN` unless explicitly required by the reasoning process for joining conditions.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### Reasoning: {reasoning}
### The final SQL is: 
'''

prompt_with_reasoning_refine_bird = '''
### Based on the given database schemas, question and external knowledge, follow the reasoning process to generate only SQL query with no explanation.
### Make sure that:
1 - Follows each step of the reasoning precisely.
2 - The order of the columns in select should be consistent with the order in the question.
3 - COUNT(*) should not be included in the SELECT statement, when it is only needed in the ORDER BY clause.
4 - Avoid using `DISTINCT` unless explicitly required by the reasoning process for filtering unique values.
5 - Avoid using `LEFT JOIN` unless explicitly required by the reasoning process for joining conditions.
6 - If external knowledge is not used in the reasoning process, incorporate the external knowledge when generating the SQL.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### External Knowledge: {evidence}
### Reasoning: {reasoning}
### The final SQL is: 
'''

prompt_correction = '''
### Write the correct SQLite SQL query corresponding to the question based on the database, the wrong SQL query and the cause of the error.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### Wrong SQL: {wrong_sql}
### Error Information: {error_message}
### Correct SQL: 
'''


prompt_correction_bird = '''
### Write the correct SQLite SQL query corresponding to the question based on the database schema, external knowledge, the wrong SQL query, and the cause of the error.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### External Knowledge: {evidence}
### Wrong SQL: {wrong_sql}
### Error Information: {error_message}
### Correct SQL: 
'''

### Write the correct SQLite SQL query corresponding to the question based on the database, the wrong SQL query and the cause of the error.
prompt_correction_reasoning = '''
### Write the correct SQLite SQL query based on the following.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Here is an example of three rows per table:
#
{table_content}
#
### Question: {question}
### Here is a snippet of the reasoning that goes into generating the wrong SQL.
{reasoning}
### Wrong SQL: {wrong_sql}
### Error Information: {error_message}
### Correct SQL:
'''




prompt_rag_act = '''
Given the database schema:
{table_schema}
Translate the natural utterance into the SQL query: {question}
{cot}
'''

#
prompt_act = '''
{demonstration}
Given the database schema:
{table_schema}
Translate the natural utterance into the SQL query: {question}
Let's think step by step.
'''


prompt_rag_reasoning_bird = '''
### Please understand external knowledge and provide the reasoning process for answering questions.
### Just provide reasoning steps, no introduction, no other explanation needed, no final SQL needs to be generated.
### Some examples of questions and their corresponding reasoning are provided based on similar question: 
#{demonstration}#

### Sqlite SQL tables, with their properties: 
#
{table_schema}
#
{foreign_key}
### Question: {question}
### External Knowledge: {evidence}
### Reasoning: 
'''





prompt_mcs = '''
### When a DB schema and a question are given, and up to five SQLite queries expressing the question are given, please choose the most accurate SQL based on the Checklist with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### Question: {question}
### Candidate SQLs:
{candidate_sql}
### Checklist:
1. The SQL should accurately represent the question.
2. The SELECT clause should not inculde any additional columns that not included in the question.
3. The order of columns in the SELECT clause must be the same as the order in the question.
4. Check if the operations are being performed correctly according to the column type.
5. Check for correct usage of JOINs to ensure relationships are accurately represented.
6. Verify that WHERE conditions are correctly filtering results based on the question.
7. Assess the necessity of GROUP BY and ORDER BY clauses based on the context of the question.
8. If there’s no SQL that satisfies all the requirements on the checklist, just choose the first SQL.

### Your choose SQL is: 
'''



prompt_sql2nl = '''
### Your goal is to understand the structure and purpose of the SQL query and rewrite it as a coherent and grammatically correct question in English with no explanation.
### Sqlite SQL tables, with their properties:
#
{table_schema}
#
{foreign_key}
### SQL query: {sql}
### Instruction:
- Accurately reflect the intent of the SQL query in the natural language question.
- Use the field names and table names from the provided schema to ensure clarity.
- Ensure the question is grammatically correct and easy to understand.
- Do not include any SQL keywords or syntax in the natural language question.
### Natural Language Question: 
'''