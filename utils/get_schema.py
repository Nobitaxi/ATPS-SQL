def get_schema(db):
    table_names = db.get_usable_table_names()
    column_namse = []
    table_schema = ''
    foreign_key = None
    columns_sql = "SELECT name FROM pragma_table_info('{table_name}')"
    referces_info = ''
    references_sql = "PRAGMA foreign_key_list('{table_name}')"
    for i in range(len(table_names)):
        table_name = table_names[i]
        referces = db.run(references_sql.format(table_name=table_name))
        if len(referces) != 0:
            referces_list = eval(referces)
            foreign_key = "### Foreign key information of SQLite tables, used for table joins:\n#\n{referces_info}#"
            for referce in referces_list:
                if referce[4] is not None:
                    referces_info += '# '+ table_name + '(' + referce[3] + ') REFERENCES ' + referce[2] + '(' + referce[4] + ')\n'
        column = db.run(columns_sql.format(table_name=table_name))
        # print("coulum:", column)
        columns_list = eval(column)
        table_info = '# ' + table_name+'(' + ", ".join([col[0] for col in columns_list]) + ')\n'
        table_schema += table_info
    # print("table_names:", table_names)
    table_schema = table_schema[:-1]
    # print("table_schema:", table_schema)
    # print("referces_info:", referces_info)
    if foreign_key is not None:
        foreign_key = foreign_key.format(referces_info=referces_info)
    # print("foreign_key:", foreign_key)
    # print("-------------------")

    return table_schema, foreign_key


if __name__ == '__main__':
    pass