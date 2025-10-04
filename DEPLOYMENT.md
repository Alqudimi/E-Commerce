# Deployment Guide

This guide explains how to deploy your E-Shop application to production.

## Replit Deployment

The application is pre-configured for deployment on Replit.

### Prerequisites
1. Ensure your PostgreSQL database is set up in Replit
2. Set the required environment variables in Replit Secrets

### Environment Variables

Set these secrets in your Replit project:

**Required:**
- `DATABASE_URL` - PostgreSQL connection string (automatically set by Replit)
- `SECRET_KEY` - JWT signing key (generate a secure random string)

**Optional (for payment processing):**
- `STRIPE_SECRET_KEY` - Stripe API secret key
- `STRIPE_PUBLISHABLE_KEY` - Stripe publishable key

### Deployment Steps

1. Click the "Deploy" button in your Replit project
2. The deployment will:
   - Build the frontend (React app)
   - Initialize the database with sample data
   - Start the backend server on port 5000
3. Your application will be available at your Replit deployment URL

### Post-Deployment

After deployment:
1. Visit your deployment URL
2. Log in with admin credentials: admin@ecommerce.com / admin123
3. Change the admin password immediately
4. Add your products or keep the sample products
5. Configure Stripe payment processing if needed

## Manual Deployment (Other Platforms)

### Prerequisites
- Server with Python 3.11+ and Node.js 18+
- PostgreSQL database
- Domain name (optional)

### Build Steps

1. Build the frontend:
```bash
cd frontend
npm install
npm run build
```

2. Install backend dependencies:
```bash
cd backend
uv sync
```

3. Set environment variables on your server

4. Initialize the database:
```bash
cd backend
uv run python seed_db.py
```

5. Start the production server:
```bash
cd backend
uv run uvicorn main:app --host 0.0.0.0 --port 5000 --workers 4
```

### Using Docker (Optional)

A Docker setup can be created for containerized deployment. Contact support for Docker configuration assistance.

### Recommended Production Settings

1. **Database Connection Pooling:**
   - Configure SQLAlchemy pool size based on your traffic
   - Enable connection recycling

2. **Security:**
   - Use HTTPS (SSL/TLS certificates)
   - Set strong SECRET_KEY
   - Configure CORS to allow only your domain
   - Enable rate limiting

3. **Performance:**
   - Use a CDN for static assets
   - Enable gzip compression
   - Set up caching headers
   - Use production-optimized database settings

4. **Monitoring:**
   - Set up application logging
   - Monitor database performance
   - Track error rates
   - Set up uptime monitoring

### Scaling Considerations

As your traffic grows:
- Use multiple uvicorn workers
- Set up load balancing
- Implement Redis for session storage
- Use a separate database server
- Enable CDN for static assets
- Consider database read replicas

## Troubleshooting

### Database Connection Issues
- Verify DATABASE_URL is correct
- Check database server is running
- Ensure database user has proper permissions

### Frontend Not Loading
- Verify the frontend was built successfully
- Check that the backend is serving static files
- Clear browser cache

### Payment Processing Errors
- Verify Stripe API keys are set correctly
- Check Stripe account is in production mode
- Review Stripe webhook configuration

### Performance Issues
- Increase uvicorn workers
- Optimize database queries
- Enable caching
- Review server resources

## Maintenance

### Updating the Application

1. Pull latest changes
2. Rebuild frontend: `cd frontend && npm run build`
3. Restart the backend server

### Database Backups

Set up regular PostgreSQL backups:
```bash
pg_dump $DATABASE_URL > backup-$(date +%Y%m%d).sql
```

### Updating Dependencies

Frontend:
```bash
cd frontend
npm update
npm audit fix
```

Backend:
```bash
cd backend
uv sync --upgrade
```

## Support

For deployment assistance, please open an issue in the repository.
