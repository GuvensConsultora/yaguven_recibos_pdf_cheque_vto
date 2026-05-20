{
    'name': 'Lupatini — Vencimiento de cheques en PDF recibos',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Localizations/Argentina',
    'summary': 'Agrega columna "Vencimiento" en la tabla de pagos del PDF de recibo (orden de pago) con la fecha de pago del cheque (account.check.payment_date).',
    'author': 'Yagüven C.G.',
    'license': 'AGPL-3',
    'depends': [
        'l10n_ar_report_payment_group',
        'account_check',
    ],
    'data': [
        'views/report_payment_group.xml',
    ],
    'installable': True,
    'application': False,
}
