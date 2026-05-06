def render_email(template_name, context):
    print(f"DEBUG: Rendering {template_name}")
    return f"Hello {context}, this is your automated email."