from django.urls import reverse

class ErrorData:

	def __init__ (self, title, message, linkText=None, linkPath=None):
		self.title = title
		self.message = message

		self.linkText = linkText
		self.linkPath = linkPath

	def toContext (self):
		return {
			"title": self.title,
			"message": self.message,
			"linkText": self.linkText,
			"linkPath": self.linkPath,
		}

ErrorsData = {
	# Нужна для конструктора displayError
	'New': ErrorData(
		title='',
		message='',
		linkText=None,
		linkPath=None
	),
	# Неизвестная ошибка
	'Unknown': ErrorData(
		title='Упс. Что-то пошло не так',
		message='Произошла неизвестная ошибка',
		linkText='Вернуться на главную',
		linkPath='%home'
	),
	'InviteNotFound': ErrorData(
		title='Приглашение не найдено',
		message='Приглашение с таким кодом не найдено',
		linkText='Ввести код повторно',
		linkPath='/sign-up/enter-code'
	),
	'InviteActivated': ErrorData(
		title='Приглашение уже испотльзовано',
		message='Приглашение с таким кодом уже кто-то использовал для регистарции',
		linkText='Вернуться на главную',
		linkPath='%home'
	),
	
}
