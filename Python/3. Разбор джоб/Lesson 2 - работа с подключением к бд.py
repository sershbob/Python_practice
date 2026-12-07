def get_paid_orders_summary(report_date):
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
		count, sum = row
		if sum == None:
			sum = 0

		return count, sum

	except:
		print('Не удалось получить отчет')
	finally:
		if conn is not None:
			conn.close()


def print_summary(summary:set):
		if summary == None:
			print('Отчет не получен')
		elif summary[0] == 0:
			print('Оплаченных заказов нет')
		else:
			print(summary)


def run_report(report_date):
	summary = get_paid_orders_summary(report_date)
	print_summary(summary=summary)
	
