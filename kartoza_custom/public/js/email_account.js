$.extend(frappe.email_defaults, {
    Resend: {
        enable_incoming: 0,
        enable_outgoing: 1,
        smtp_server: "smtp.resend.com",
        smtp_port: 587,
        use_tls: 1,
    },
});
