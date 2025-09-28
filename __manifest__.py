{
    "name": "Booking Order Moh Nurhidayatush Shodiq",
    "author": "Moh Nurhidayatush Shodiq",
    'installable': True,
    'application': True,

    'depends': ['base', 'sale'],
    "data": [
        "security/ir.model.access.csv",
        "views/service_team_views.xml",
        "views/work_order_wizard.xml",
        "views/work_order_views.xml",
        "views/booking_order_views.xml",
        "report/report.xml",
        "report/report_work_order.xml",
        "views/menu.xml",

    ]
}