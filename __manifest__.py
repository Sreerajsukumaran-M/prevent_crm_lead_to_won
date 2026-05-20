{
    'name': 'prevent crm lead',
    'version': '1.0',
    'summary': 'prevent crm lead',
    'category': 'Real Estate',
    'depends': ['base','crm'],
    'data': [
        'security/ir.model.access.csv',
        'views/crm_lead_view.xml',
    ],
    'installable': True,
    'application': True,
}