# Production Setup Guide

This guide will help you prepare the E-Shop application for production deployment.

## Pre-Deployment Checklist

### 1. Environment Variables

Set these environment variables in your Replit Secrets (or hosting platform):

**Required:**
```
DATABASE_URL=<your-postgresql-connection-string>
SECRET_KEY=<generate-secure-random-string>
```

To generate a secure SECRET_KEY, run:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

**Optional (for Stripe payments):**
```
STRIPE_SECRET_KEY=<your-stripe-secret-key>
STRIPE_PUBLISHABLE_KEY=<your-stripe-publishable-key>
```

### 2. Database Initialization

After deploying, initialize the database with admin user and sample products:

```bash
cd backend
uv run python seed_db.py
```

This creates:
- Admin user: admin@ecommerce.com / admin123
- 6 sample products with real images

**Important:** Change the admin password immediately after first login!

### 3. Security Checklist

- ✅ Strong SECRET_KEY set (32+ characters, randomly generated)
- ✅ Admin password changed from default
- ✅ Database connection uses SSL in production
- ✅ HTTPS enabled (handled by Replit deployment)
- ⚠️ Consider adding rate limiting for production (not currently implemented)
- ⚠️ Review CORS settings if deploying to custom domain

### 4. Deployment Configuration

The application is configured with:
- **Deployment Type:** VM (Always running)
- **Build Command:** `cd frontend && npm run build`
- **Run Command:** `cd backend && uv run python seed_db.py && uv run uvicorn main:app --host 0.0.0.0 --port 5000`

The backend serves both the API and the built frontend files.

### 5. Post-Deployment Tasks

1. **Test the Application:**
   - Visit your deployment URL
   - Log in with admin credentials
   - Test product browsing, cart, and order placement
   - Verify all admin functions work

2. **Change Admin Password:**
   - Log in as admin
   - Go to account settings (if implemented) or create a new admin user
   - Delete or change the default admin account

3. **Customize Products:**
   - Remove sample products if not needed
   - Add your actual product catalog
   - Update product images and descriptions

4. **Configure Stripe (Optional):**
   - Set up your Stripe account
   - Add STRIPE_SECRET_KEY and STRIPE_PUBLISHABLE_KEY
   - Test payment processing in Stripe test mode first

### 6. Production Monitoring

Consider implementing:
- Application logging and error tracking
- Database performance monitoring
- Uptime monitoring
- User analytics

### 7. Backup Strategy

Set up regular backups:
- Database backups (daily recommended)
- Environment variables documentation
- Code repository backups (Git)

## Scaling Considerations

As your traffic grows:

1. **Application Level:**
   - Increase uvicorn workers: `--workers 4`
   - Enable caching for product listings
   - Optimize database queries

2. **Infrastructure:**
   - Use CDN for static assets
   - Implement Redis for session storage
   - Consider read replicas for database

3. **Security:**
   - Add rate limiting middleware
   - Implement CAPTCHA for registration
   - Enable security headers

## Troubleshooting

### Database Connection Issues
- Verify DATABASE_URL is correctly set
- Check database server status
- Ensure network access to database

### Static Files Not Loading
- Verify frontend build completed successfully
- Check that dist directory exists
- Review browser console for errors

### Authentication Issues
- Verify SECRET_KEY is set
- Check token expiration settings
- Review CORS configuration

## Support

For deployment issues:
1. Check the logs in your deployment dashboard
2. Review the error messages
3. Consult the main README.md and API.md documentation

## Performance Optimization

### Database Optimization
- Add indexes for frequently queried fields
- Enable connection pooling
- Use database query optimization

### Frontend Optimization
- Images are already optimized via Unsplash CDN
- Consider implementing lazy loading
- Enable gzip compression (handled by Replit)

### Backend Optimization
- Cache product listings
- Implement pagination for large datasets
- Use async database operations where beneficial

## Maintenance Schedule

Recommended maintenance tasks:

**Weekly:**
- Review error logs
- Monitor database size
- Check for failed transactions

**Monthly:**
- Update dependencies
- Review security alerts
- Backup verification
- Performance analysis

**Quarterly:**
- Security audit
- Load testing
- Disaster recovery testing

---

Your E-Shop application is now ready for production deployment!
