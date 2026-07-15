import tornado.ioloop
import tornado.web
from tornado.httpserver import HTTPServer
from pathlib import Path

from config.settings import BASE_DIR, APP_PORT, COOKIE_SECRET, DEBUG
from app.controllers.auth import LoginHandler, LogoutHandler, RegisterHandler
from app.controllers.user import UserIndexHandler, ChatHandler, GetConversationHandler, DeleteConversationHandler, GetModelsHandler, GetEmployeesHandler
from app.controllers.chat_stream import ChatStreamHandler
from app.controllers.admin_main import AdminLoginHandler, AdminLogoutHandler, AdminIndexHandler
from app.models.db import init_db

def webapp():
    return tornado.web.Application([
        (r"/", LoginHandler),
        (r"/register", RegisterHandler),
        (r"/index", UserIndexHandler),
        (r"/logout", LogoutHandler),
        (r"/api/chat", ChatStreamHandler),
        (r"/api/get_conversation", GetConversationHandler),
        (r"/api/delete_conversation", DeleteConversationHandler),
        (r"/api/get_models", GetModelsHandler),
        (r"/api/get_employees", GetEmployeesHandler),
        (r"/admin", AdminLoginHandler),
        (r"/admin/index", AdminIndexHandler),
        (r"/admin/logout", AdminLogoutHandler),
        (r"/admin/user", "app.controllers.admin.user.UserListHandler"),
        (r"/admin/user/add", "app.controllers.admin.user.UserAddHandler"),
        (r"/admin/user/edit", "app.controllers.admin.user.UserEditHandler"),
        (r"/admin/user/delete", "app.controllers.admin.user.UserDeleteHandler"),
        (r"/admin/user/status", "app.controllers.admin.user.UserStatusHandler"),
        (r"/admin/role", "app.controllers.admin.role.RoleListHandler"),
        (r"/admin/role/add", "app.controllers.admin.role.RoleAddHandler"),
        (r"/admin/role/edit", "app.controllers.admin.role.RoleEditHandler"),
        (r"/admin/role/delete", "app.controllers.admin.role.RoleDeleteHandler"),
        (r"/admin/role/permissions", "app.controllers.admin.role.RolePermissionsHandler"),
        (r"/admin/function", "app.controllers.admin.function.FunctionListHandler"),
        (r"/admin/function/add", "app.controllers.admin.function.FunctionAddHandler"),
        (r"/admin/function/edit", "app.controllers.admin.function.FunctionEditHandler"),
        (r"/admin/function/delete", "app.controllers.admin.function.FunctionDeleteHandler"),
        (r"/admin/function/status", "app.controllers.admin.function.FunctionStatusHandler"),
        (r"/admin/menu", "app.controllers.admin.menu.MenuListHandler"),
        (r"/admin/menu/sort", "app.controllers.admin.menu.MenuSortHandler"),
        (r"/admin/menu/preview", "app.controllers.admin.menu.MenuPreviewHandler"),
        (r"/admin/watch", "app.controllers.admin.watch.WatchHandler"),
        (r"/admin/watch_source", "app.controllers.admin.watch_source.WatchSourceHandler"),
        (r"/admin/watch_source/add", "app.controllers.admin.watch_source.WatchSourceAddHandler"),
        (r"/admin/watch_source/edit/(\d+)", "app.controllers.admin.watch_source.WatchSourceEditHandler"),
        (r"/admin/model_engine", "app.controllers.admin.model_engine.ModelEngineHandler"),
        (r"/admin/model_engine/add", "app.controllers.admin.model_engine.ModelEngineAddHandler"),
        (r"/admin/model_engine/edit/(\d+)", "app.controllers.admin.model_engine.ModelEngineEditHandler"),
        (r"/admin/model_engine/test", "app.controllers.admin.model_engine.ModelEngineTestHandler"),
        (r"/admin/model_engine/sse", "app.controllers.admin.model_engine.ModelEngineSSEHandler"),
        (r"/admin/digital_employee", "app.controllers.admin.digital_employee.DigitalEmployeeHandler"),
        (r"/admin/digital_employee/add", "app.controllers.admin.digital_employee.DigitalEmployeeAddHandler"),
        (r"/admin/digital_employee/edit/(\d+)", "app.controllers.admin.digital_employee.DigitalEmployeeEditHandler"),
        (r"/admin/digital_employee/preview", "app.controllers.admin.digital_employee.DigitalEmployeePreviewHandler"),
        (r"/admin/data_repository", "app.controllers.admin.data_repository.DataRepositoryHandler"),
    ],
    cookie_secret=COOKIE_SECRET,
    login_url="/",
    xsrf_cookies=True,
    debug=DEBUG,
    template_path=str(BASE_DIR / "app" / "templates"),
    static_path=str(BASE_DIR / "app" / "static"),
    compiled_template_cache=False,
    static_hash_cache=False,
    )

if __name__ == '__main__':
    init_db()
    webapp = webapp()
    server = tornado.httpserver.HTTPServer(webapp)
    server.listen(APP_PORT)
    print(f"Server Started: http://localhost:{APP_PORT}/", flush=True)
    tornado.ioloop.IOLoop.current().start()
