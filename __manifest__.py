{
    'name': 'Car Rental Management',
    'version': '1.0',
    'summary': 'Car Rental Management Application',
    'category': 'Services',
    'author': 'Oumaima',
    'license': 'LGPL-3',

    'depends': [
        'base',
    ],

    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/customer_views.xml',
        'views/vehicle_views.xml',
        'views/reservation_views.xml',
        'views/rental_views.xml',
        'views/payment_views.xml',
        'views/dashboard_views.xml',
    ],

    'application': True,
    'installable': True,
}