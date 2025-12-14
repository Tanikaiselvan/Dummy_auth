import resend
import os
from fastapi import HTTPException


# Initialize Resend with API key
resend.api_key = os.getenv("RESEND_API_KEY")


def send_otp_email(email: str, otp_code: str) -> bool:
    """
    Send OTP verification email to user
    
    Args:
        email: User's email address
        otp_code: 6-digit OTP code
        
    Returns:
        True if email sent successfully
        
    Raises:
        HTTPException if email sending fails
    """
    
    app_name = os.getenv("APP_NAME", "Our App")
    from_email = os.getenv("FROM_EMAIL", "onboarding@resend.dev")
    
    try:
        params = {
            "from": from_email,
            "to": [email],
            "subject": f"Verify your email - {app_name}",
            "html": f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <style>
                        body {{
                            font-family: Arial, sans-serif;
                            line-height: 1.6;
                            color: #333;
                        }}
                        .container {{
                            max-width: 600px;
                            margin: 0 auto;
                            padding: 20px;
                        }}
                        .otp-box {{
                            background-color: #f4f4f4;
                            border: 2px solid #ddd;
                            border-radius: 5px;
                            padding: 20px;
                            text-align: center;
                            font-size: 32px;
                            font-weight: bold;
                            letter-spacing: 5px;
                            margin: 20px 0;
                        }}
                        .warning {{
                            color: #e74c3c;
                            font-size: 14px;
                        }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <h2>Welcome to {app_name}!</h2>
                        <p>Thank you for signing up. Please verify your email address to complete your registration.</p>
                        
                        <p>Your verification code is:</p>
                        <div class="otp-box">{otp_code}</div>
                        
                        <p>This code will expire in <strong>10 minutes</strong>.</p>
                        
                        <p class="warning">⚠️ Do not share this code with anyone. We will never ask for your verification code.</p>
                        
                        <p>If you didn't request this code, please ignore this email.</p>
                        
                        <hr>
                        <p style="font-size: 12px; color: #777;">
                            This is an automated email. Please do not reply to this message.
                        </p>
                    </div>
                </body>
                </html>
            """
        }
        
        # Send email via Resend
        response = resend.Emails.send(params)
        
        print(f"✅ OTP email sent to {email} - ID: {response['id']}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to send OTP email to {email}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to send verification email: {str(e)}"
        )
