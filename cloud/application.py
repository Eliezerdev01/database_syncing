from sql_database import driver, web_links, api_routes, tables

with driver.app.app_context():
    driver.db.create_all()
    
driver.app.run(debug=True, host="0.0.0.0")