import frappe
from frappe import whitelist


# ruleid: whitelisted-method-without-http-methods
@frappe.whitelist()
def no_methods():
	pass


# ruleid: whitelisted-method-without-http-methods
@frappe.whitelist(methods=None)
def methods_none():
	pass


# ruleid: whitelisted-method-without-http-methods
@whitelist()
def imported_decorator():
	pass


# ok: whitelisted-method-without-http-methods
@whitelist(methods=["POST"])
def imported_decorator_with_methods():
	pass


# ruleid: whitelisted-method-without-http-methods
@frappe.whitelist(allow_guest=True)
def guest_no_methods():
	pass


# ok: whitelisted-method-without-http-methods
@frappe.whitelist(methods=["POST"])
def write():
	pass


# ok: whitelisted-method-without-http-methods
@frappe.whitelist(methods=["GET", "POST"])
def read():
	pass


# ok: whitelisted-method-without-http-methods
@frappe.whitelist(allow_guest=True, methods=["POST"])
def guest_write():
	pass


class Doc:
	# ruleid: whitelisted-method-without-http-methods
	@frappe.whitelist()
	def doc_no_methods(self):
		pass

	# ok: whitelisted-method-without-http-methods
	@frappe.whitelist(methods=["POST"])
	def doc_write(self):
		pass


# ok: whitelisted-method-without-http-methods
def not_whitelisted():
	pass
