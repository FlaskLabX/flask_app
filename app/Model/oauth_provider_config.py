from app.extensions import db

class OAuthProviderConfig(db.Model):
    __tablename__ = 'oauth_provider_config'
    name = db.Column(db.String(50), primary_key=True) # e.g., 'google', 'github', 'twitter'
    is_active = db.Column(db.Boolean, default=True, index=True)
    provider_type = db.Column(db.String(10), nullable=False) # 'oauth1' or 'oauth2'

    client_id = db.Column(db.String(255), nullable=False)
    # 重要: 在生产环境中，不建议直接存储 Secret。
    # 考虑使用环境变量引用或其他安全存储机制。
    client_secret = db.Column(db.String(255), nullable=False) 
    
    # Common URLs
    authorize_url = db.Column(db.String(512), nullable=False)
    access_token_url = db.Column(db.String(512), nullable=False)
    base_url = db.Column(db.String(512)) # API base URL
    profile_endpoint = db.Column(db.String(512)) # Endpoint to get user profile

    # OAuth 2.0 specific
    access_token_method = db.Column(db.String(10), default='POST') # Usually POST for OAuth2
    request_token_params = db.Column(db.Text) # JSON encoded string for scope etc.

    # OAuth 1.0a specific
    request_token_url = db.Column(db.String(512)) # Only for OAuth1

    def __repr__(self):
        return f'<OAuthProviderConfig {self.name}>' 