from app.extensions import ma
from app.models import Task
from marshmallow import fields

class TaskSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Task
        load_instance = True
    
    id = fields.Integer(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    title = fields.String(required=True)