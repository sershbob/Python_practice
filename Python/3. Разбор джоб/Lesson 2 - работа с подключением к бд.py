conn = None

try:
    conn = connect_gp()

    with conn.cursor() as cur:
        cur.execute(    
			'''
			SELECT COUNT(*), SUM(amount)
		    FROM orders
		    WHERE sale_date = %s
				AND status = %s
			''',
		    (report_date, 'paid')
		)
        row = cur.fetchone()
except:
	print('Не удалось получить отчет')
finally:
    if conn is not None:
        conn.close()

