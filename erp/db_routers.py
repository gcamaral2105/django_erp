APP_TO_DB = {
    'core': 'prod',
    'contracts': 'prod',
    'planning': 'prod',
    'simulation': 'sim',
    'analytics': 'dw',
    'common': 'prod',   # outbox/audit live with prod writes by default
    'interfaces': 'prod'
}

class AppRouter:
    def db_for_read(self, model, **hints):
        return APP_TO_DB.get(model._meta.app_label)
    
    def db_for_write(self, model, **hints):
        return APP_TO_DB.get(model._meta.app_label)
    
    def allow_relation(self, obj1, obj2, **hints):
        return True # allow cross-app relations if needed at Python layer
    
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        target = APP_TO_DB.get(app_label)
        return db == target