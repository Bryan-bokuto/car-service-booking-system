from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from datetime import date, timedelta
import mysql.connector

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


app = Flask(__name__)

app.secret_key = "change-this-to-a-random-secret-key"


def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="booking_system"
    )

    return connection


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            message = "Passwords do not match."
            return render_template(
                "register.html",
                message=message
            )

        hashed_password = generate_password_hash(password)

        connection = get_db_connection()
        cursor = connection.cursor()

        sql = """
            INSERT INTO users (name, email, password)
            VALUES (%s, %s, %s)
        """

        values = (
            name,
            email,
            hashed_password
        )

        try:
            cursor.execute(sql, values)
            connection.commit()

            user_id = cursor.lastrowid

            # Automatically log user in
            session["user_id"] = user_id
            session["name"] = name
            session["email"] = email

            return redirect(url_for("home"))

        except mysql.connector.IntegrityError:
            message = "This email is already registered."

        finally:
            cursor.close()
            connection.close()

    return render_template(
        "register.html",
        message=message
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        sql = "SELECT * FROM users WHERE email = %s"

        cursor.execute(sql, (email,))
        user = cursor.fetchone()

        cursor.close()
        connection.close()

        if user is None:
            message = "Email not registered."

        elif not check_password_hash(
            user["password"],
            password
        ):
            message = "Incorrect password."

        else:
            session["user_id"] = user["user_id"]
            session["name"] = user["name"]
            session["email"] = user["email"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect(url_for("admin_dashboard"))

            return redirect(url_for("home"))

    return render_template(
        "login.html",
        message=message
    )


@app.route("/logout")
def logout():
    session.clear()

    return redirect(url_for("home"))


@app.route("/settings", methods=["GET", "POST"])
def settings():

    if "user_id" not in session:
        return redirect(url_for("login"))

    message = ""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE user_id = %s",
        (session["user_id"],)
    )

    user = cursor.fetchone()

    cursor.execute("SELECT * FROM car_brands ORDER BY brand_name")
    brands = cursor.fetchall()

    cursor.execute("SELECT * FROM car_types ORDER BY type_name")
    car_types = cursor.fetchall()

    cursor.execute("SELECT * FROM engine_displacements ORDER BY displacement_cc")
    displacements = cursor.fetchall()

    cursor.execute("""
        SELECT cars.*, car_brands.brand_name, car_types.type_name, engine_displacements.displacement_cc
        FROM cars
        JOIN car_brands ON cars.brand_id = car_brands.brand_id
        JOIN car_types ON cars.type_id = car_types.type_id
        JOIN engine_displacements ON cars.displacement_id = engine_displacements.displacement_id
        WHERE cars.user_id = %s
        ORDER BY cars.car_id DESC
    """, (session["user_id"],))

    cars = cursor.fetchall()

    

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]

        current_password = request.form["current_password"]
        new_password = request.form["new_password"]
        confirm_password = request.form["confirm_password"]

        # User wants to change password
        if new_password:

            if not current_password:
                message = "Please enter your current password."

            elif not check_password_hash(
                user["password"],
                current_password
            ):
                message = "Current password is incorrect."

            elif new_password != confirm_password:
                message = "New passwords do not match."

            else:
                hashed_password = generate_password_hash(
                    new_password
                )

                sql = """
                    UPDATE users
                    SET name = %s,
                        email = %s,
                        password = %s
                    WHERE user_id = %s
                """

                values = (
                    name,
                    email,
                    hashed_password,
                    session["user_id"]
                )

                cursor.execute(sql, values)
                connection.commit()

                session["name"] = name
                session["email"] = email

                message = (
                    "Profile and password updated successfully."
                )

        # User only changes name/email
        else:

            sql = """
                UPDATE users
                SET name = %s,
                    email = %s
                WHERE user_id = %s
            """

            values = (
                name,
                email,
                session["user_id"]
            )

            cursor.execute(sql, values)
            connection.commit()

            session["name"] = name
            session["email"] = email

            message = "Profile updated successfully."

        # Refresh user information
        cursor.execute(
            "SELECT * FROM users WHERE user_id = %s",
            (session["user_id"],)
        )

        user = cursor.fetchone()

    cursor.close()
    connection.close()
    return render_template("settings.html", user=user, message=message, brands=brands, car_types=car_types, displacements=displacements, cars=cars)

  
@app.route("/add-car", methods=["POST"])
def add_car():

    if "user_id" not in session:
        return redirect(url_for("login"))

    car_name = request.form["car_name"]
    number_plate = request.form["number_plate"]
    color = request.form["color"]
    brand_id = request.form["brand_id"]
    type_id = request.form["type_id"]
    displacement_id = request.form["displacement_id"]

    connection = get_db_connection()
    cursor = connection.cursor()

    sql = """
        INSERT INTO cars
        (user_id, car_name, number_plate, color, brand_id, type_id, displacement_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        session["user_id"],
        car_name,
        number_plate,
        color,
        brand_id,
        type_id,
        displacement_id
    )

    cursor.execute(sql, values)
    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("settings"))




@app.route("/book-service", methods=["GET", "POST"])
@app.route("/book-service", methods=["GET", "POST"])
def book_service():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)


    # =================================
    # BOOK APPOINTMENT
    # =================================

    if request.method == "POST":

        car_id = request.form["car_id"]
        appointment_date = request.form["appointment_date"]

        selected_services = request.form.getlist("services")


        # No service selected
        if not selected_services:

            cursor.close()
            connection.close()

            session["booking_error"] = "Please select at least one service."

            return redirect(url_for("book_service"))


        # =================================
        # CHECK CAR BELONGS TO USER
        # =================================

        cursor.execute("""
            SELECT *
            FROM cars
            WHERE car_id = %s
            AND user_id = %s
        """, (
            car_id,
            session["user_id"]
        ))

        car = cursor.fetchone()


        if car is None:

            cursor.close()
            connection.close()

            session["booking_error"] = "Invalid car selected."

            return redirect(url_for("book_service"))


        # =================================
        # CHECK DATE
        # Only Received bookings block date
        # =================================

        cursor.execute("""
            SELECT booking_id
            FROM bookings
            WHERE appointment_date = %s
            AND status = 'Received'
        """, (
            appointment_date,
        ))

        existing_booking = cursor.fetchone()


        if existing_booking:

            cursor.close()
            connection.close()

            session["booking_error"] = (
                "This appointment date is no longer available."
            )

            return redirect(url_for("book_service"))


        # =================================
        # GET SELECTED PRODUCTS
        # =================================

        selected_products = []
        total_price = 0


        for service_id in selected_services:

            product_id = request.form.get(
                "product_" + service_id
            )


            if not product_id:

                cursor.close()
                connection.close()

                session["booking_error"] = (
                    "Please select an option for every selected service."
                )

                return redirect(url_for("book_service"))


            # Get actual product and price
            cursor.execute("""
                SELECT product_id, service_id,
                       product_name, price
                FROM service_product
                WHERE product_id = %s
                AND service_id = %s
                AND is_active = 1
            """, (
                product_id,
                service_id
            ))

            product = cursor.fetchone()


            if product is None:

                cursor.close()
                connection.close()

                session["booking_error"] = (
                    "One of the selected service options is invalid."
                )

                return redirect(url_for("book_service"))


            selected_products.append(product)

            total_price += float(product["price"])


        # =================================
        # CREATE BOOKING
        # =================================

        try:

            cursor.execute("""
                INSERT INTO bookings
                (
                    user_id,
                    car_id,
                    appointment_date,
                    total_price,
                    status
                )
                VALUES (%s, %s, %s, %s, %s)
            """, (
                session["user_id"],
                car_id,
                appointment_date,
                total_price,
                "Received"
            ))


            booking_id = cursor.lastrowid


            # =================================
            # SAVE BOOKING ITEMS
            # =================================

            for product in selected_products:

                cursor.execute("""
                    INSERT INTO booking_items
                    (
                        booking_id,
                        product_id,
                        price
                    )
                    VALUES (%s, %s, %s)
                """, (
                    booking_id,
                    product["product_id"],
                    product["price"]
                ))


            # =================================
            # CREATE NOTIFICATION
            # =================================

            cursor.execute("""
                INSERT INTO notifications
                (
                    user_id,
                    booking_id,
                    message
                )
                VALUES (%s, %s, %s)
            """, (
                session["user_id"],
                booking_id,
                "Your appointment has been received."
            ))


            connection.commit()


            session["booking_success"] = (
                "Appointment booked successfully."
            )


            cursor.close()
            connection.close()


            return redirect(
                url_for("my_bookings")
            )


        except mysql.connector.IntegrityError:

            connection.rollback()

            cursor.close()
            connection.close()


            session["booking_error"] = (
                "This appointment date has already been booked."
            )


            return redirect(
                url_for("book_service")
            )


    # =================================
    # LOAD USER CARS
    # =================================

    cursor.execute("""
        SELECT
            cars.*,
            car_brands.brand_name,
            car_types.type_name

        FROM cars

        JOIN car_brands
            ON cars.brand_id = car_brands.brand_id

        JOIN car_types
            ON cars.type_id = car_types.type_id

        WHERE cars.user_id = %s

        ORDER BY cars.car_name
    """, (
        session["user_id"],
    ))

    cars = cursor.fetchall()


    # =================================
    # LOAD SERVICES
    # =================================

    cursor.execute("""
        SELECT *
        FROM services
        WHERE is_active = 1
        ORDER BY service_name
    """)

    services = cursor.fetchall()


    # =================================
    # LOAD SERVICE PRODUCTS
    # =================================

    for service in services:

        cursor.execute("""
            SELECT *
            FROM service_product
            WHERE service_id = %s
            AND is_active = 1
            ORDER BY price ASC
        """, (
            service["service_id"],
        ))

        service["products"] = cursor.fetchall()


    # =================================
    # LOAD BOOKED DATES
    # Only Received = unavailable
    # =================================

    cursor.execute("""
        SELECT appointment_date
        FROM bookings
        WHERE status = 'Received'
    """)


    booked_dates = {
        row["appointment_date"]
        for row in cursor.fetchall()
    }


    # =================================
    # GENERATE NEXT 31 DAYS
    # =================================

    calendar_days = []

    today = date.today()


    for i in range(31):

        current_date = today + timedelta(days=i)


        calendar_days.append({
            "date": current_date.isoformat(),
            "day": current_date.day,
            "day_name": current_date.strftime("%a"),
            "month": current_date.strftime("%b"),
            "available": current_date not in booked_dates
        })


    # =================================
    # ERROR MESSAGE
    # =================================

    booking_error = session.pop(
        "booking_error",
        None
    )


    cursor.close()
    connection.close()


    return render_template(
        "book_service.html",
        cars=cars,
        services=services,
        calendar_days=calendar_days,
        booking_error=booking_error
    )


@app.route("/my-bookings")
def my_bookings():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)


    cursor.execute("""
        SELECT bookings.*, cars.car_name, cars.number_plate,
        car_brands.brand_name
        FROM bookings
        JOIN cars ON bookings.car_id = cars.car_id
        JOIN car_brands ON cars.brand_id = car_brands.brand_id
        WHERE bookings.user_id = %s
        ORDER BY
            CASE
                WHEN bookings.status = 'Received' THEN 1
                WHEN bookings.status = 'Completed' THEN 2
                WHEN bookings.status = 'Cancelled' THEN 3
                ELSE 4
            END,
            bookings.appointment_date DESC
    """, (session["user_id"],))

    bookings = cursor.fetchall()


    # Get service items for each booking
    for booking in bookings:

        cursor.execute("""
            SELECT booking_items.*, service_product.product_name,
            services.service_name
            FROM booking_items
            JOIN service_product
                ON booking_items.product_id = service_product.product_id
            JOIN services
                ON service_product.service_id = services.service_id
            WHERE booking_items.booking_id = %s
        """, (booking["booking_id"],))

        booking["items"] = cursor.fetchall()


    success_message = session.pop("booking_success", None)

    cursor.close()
    connection.close()


    return render_template(
        "my_bookings.html",
        bookings=bookings,
        success_message=success_message
    )

@app.route("/admin")
def admin_dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT role FROM users WHERE user_id = %s", (session["user_id"],))
    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if user is None or user["role"] != "admin":
        return redirect(url_for("home"))

    return render_template("admin.html")

@app.route("/admin/brands", methods=["GET", "POST"])
def admin_brands():

    # Only admins can access this page
    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))


    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""


    # =========================
    # ADD / DELETE BRAND
    # =========================

    if request.method == "POST":

        action = request.form.get("action")


        # ADD BRAND
        if action == "add":

            brand_name = request.form.get("brand_name", "").strip()

            if not brand_name:

                message = "Please enter a brand name."

            else:

                # Check whether brand already exists
                cursor.execute("""
                    SELECT brand_id
                    FROM car_brands
                    WHERE LOWER(brand_name) = LOWER(%s)
                """, (brand_name,))

                existing_brand = cursor.fetchone()

                if existing_brand:

                    message = "This car brand already exists."

                else:

                    cursor.execute("""
                        INSERT INTO car_brands (brand_name)
                        VALUES (%s)
                    """, (brand_name,))

                    connection.commit()

                    message = "Car brand added successfully."


        # DELETE SELECTED BRANDS
        elif action == "delete":

            selected_ids = request.form.getlist("selected_ids")

            if not selected_ids:

                message = "Please select at least one brand to delete."

            else:

                try:

                    for brand_id in selected_ids:

                        cursor.execute("""
                            DELETE FROM car_brands
                            WHERE brand_id = %s
                        """, (brand_id,))

                    connection.commit()

                    message = "Selected car brand(s) deleted successfully."

                except mysql.connector.IntegrityError:

                    connection.rollback()

                    message = (
                        "Unable to delete one or more brands because "
                        "they are currently used by registered cars."
                    )


    # =========================
    # LOAD BRANDS
    # =========================

    cursor.execute("""
        SELECT *
        FROM car_brands
        ORDER BY brand_name
    """)

    brands = cursor.fetchall()

    cursor.close()
    connection.close()


    return render_template(
        "admin_brands.html",
        brands=brands,
        message=message
    )

@app.route("/admin/types", methods=["GET", "POST"])
def admin_types():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        if action == "add":

            type_name = request.form.get("type_name", "").strip()

            if not type_name:
                message = "Please enter a car type."

            else:
                cursor.execute("""
                    SELECT type_id
                    FROM car_types
                    WHERE LOWER(type_name) = LOWER(%s)
                """, (type_name,))

                existing_type = cursor.fetchone()

                if existing_type:
                    message = "This car type already exists."

                else:
                    cursor.execute("""
                        INSERT INTO car_types (type_name)
                        VALUES (%s)
                    """, (type_name,))

                    connection.commit()
                    message = "Car type added successfully."


        elif action == "delete":

            selected_ids = request.form.getlist("selected_ids")

            if not selected_ids:
                message = "Please select at least one car type to delete."

            else:

                try:

                    for type_id in selected_ids:

                        cursor.execute("""
                            DELETE FROM car_types
                            WHERE type_id = %s
                        """, (type_id,))

                    connection.commit()
                    message = "Selected car type(s) deleted successfully."

                except mysql.connector.IntegrityError:

                    connection.rollback()

                    message = "Unable to delete one or more car types because they are currently used by registered cars."


    cursor.execute("""
        SELECT *
        FROM car_types
        ORDER BY type_name
    """)

    car_types = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("admin_types.html", car_types=car_types, message=message)

@app.route("/admin/displacements", methods=["GET", "POST"])
def admin_displacements():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        # =========================
        # ADD DISPLACEMENT
        # =========================

        if action == "add":

            displacement_cc = request.form.get(
                "displacement_cc",
                ""
            ).strip()

            if not displacement_cc:

                message = "Please enter an engine displacement."

            else:

                # Check if displacement already exists
                cursor.execute("""
                    SELECT displacement_id
                    FROM engine_displacements
                    WHERE displacement_cc = %s
                """, (displacement_cc,))

                existing_displacement = cursor.fetchone()

                if existing_displacement:

                    message = "This engine displacement already exists."

                else:

                    cursor.execute("""
                        INSERT INTO engine_displacements
                        (displacement_cc)
                        VALUES (%s)
                    """, (displacement_cc,))

                    connection.commit()

                    message = "Engine displacement added successfully."


        # =========================
        # DELETE DISPLACEMENT
        # =========================

        elif action == "delete":

            selected_ids = request.form.getlist(
                "selected_ids"
            )

            if not selected_ids:

                message = (
                    "Please select at least one "
                    "engine displacement to delete."
                )

            else:

                try:

                    for displacement_id in selected_ids:

                        cursor.execute("""
                            DELETE FROM engine_displacements
                            WHERE displacement_id = %s
                        """, (displacement_id,))

                    connection.commit()

                    message = (
                        "Selected engine displacement(s) "
                        "deleted successfully."
                    )

                except mysql.connector.IntegrityError:

                    connection.rollback()

                    message = (
                        "Unable to delete one or more engine "
                        "displacements because they are currently "
                        "used by registered cars."
                    )


    # =========================
    # LOAD DISPLACEMENTS
    # =========================

    cursor.execute("""
        SELECT *
        FROM engine_displacements
        ORDER BY displacement_cc
    """)

    displacements = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "admin_displacements.html",
        displacements=displacements,
        message=message
    )

@app.route("/admin/services", methods=["GET", "POST"])
def admin_services():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        if action == "add":

            service_name = request.form.get("service_name", "").strip()
            description = request.form.get("description", "").strip()

            if not service_name:
                message = "Please enter a service name."

            else:
                cursor.execute("""
                    SELECT service_id
                    FROM services
                    WHERE LOWER(service_name) = LOWER(%s)
                """, (service_name,))

                existing_service = cursor.fetchone()

                if existing_service:
                    message = "This service already exists."

                else:
                    cursor.execute("""
                        INSERT INTO services (service_name, description, is_active)
                        VALUES (%s, %s, 1)
                    """, (service_name, description))

                    connection.commit()
                    message = "Service added successfully."


        elif action == "delete":

            selected_ids = request.form.getlist("selected_ids")

            if not selected_ids:
                message = "Please select at least one service to delete."

            else:
                try:

                    for service_id in selected_ids:
                        cursor.execute("""
                            DELETE FROM services
                            WHERE service_id = %s
                        """, (service_id,))

                    connection.commit()
                    message = "Selected service(s) deleted successfully."

                except mysql.connector.IntegrityError:

                    connection.rollback()
                    message = "Unable to delete one or more services because they are currently used by service products."


    cursor.execute("""
        SELECT *
        FROM services
        ORDER BY service_name
    """)

    services = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("admin_services.html", services=services, message=message)


@app.route("/admin/products", methods=["GET", "POST"])
def admin_products():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        if action == "add":

            service_id = request.form.get("service_id")
            product_name = request.form.get("product_name", "").strip()
            description = request.form.get("description", "").strip()
            price = request.form.get("price", "").strip()

            if not service_id or not product_name or not price:
                message = "Please fill in all required fields."

            else:

                cursor.execute("""
                    SELECT product_id
                    FROM service_product
                    WHERE service_id = %s
                    AND LOWER(product_name) = LOWER(%s)
                """, (service_id, product_name))

                existing_product = cursor.fetchone()

                if existing_product:
                    message = "This service product already exists."

                else:

                    cursor.execute("""
                        INSERT INTO service_product
                        (service_id, product_name, description, price, is_active)
                        VALUES (%s, %s, %s, %s, 1)
                    """, (service_id, product_name, description, price))

                    connection.commit()
                    message = "Service product added successfully."


        elif action == "delete":

            selected_ids = request.form.getlist("selected_ids")

            if not selected_ids:
                message = "Please select at least one service product to delete."

            else:

                try:

                    for product_id in selected_ids:

                        cursor.execute("""
                            DELETE FROM service_product
                            WHERE product_id = %s
                        """, (product_id,))

                    connection.commit()
                    message = "Selected service product(s) deleted successfully."

                except mysql.connector.IntegrityError:

                    connection.rollback()
                    message = "Unable to delete one or more products because they are currently used in bookings."


    # Services for dropdown
    cursor.execute("""
        SELECT service_id, service_name
        FROM services
        WHERE is_active = 1
        ORDER BY service_name
    """)

    services = cursor.fetchall()


    # Product listing
    cursor.execute("""
        SELECT service_product.*, services.service_name
        FROM service_product
        JOIN services ON service_product.service_id = services.service_id
        ORDER BY services.service_name, service_product.product_name
    """)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("admin_products.html", services=services, products=products, message=message)

@app.route("/admin/bookings", methods=["GET", "POST"])
def admin_bookings():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    message = ""

    # =========================
    # UPDATE BOOKING STATUS
    # =========================

    if request.method == "POST":

        booking_id = request.form.get("booking_id")
        new_status = request.form.get("status")

        allowed_statuses = [
            "Received",
            "Completed",
            "Cancelled"
        ]

        if new_status not in allowed_statuses:
            message = "Invalid booking status."

        else:

            cursor.execute("""
                UPDATE bookings
                SET status = %s,
                    status_updated_at = NOW()
                WHERE booking_id = %s
            """, (
                new_status,
                booking_id
            ))

            connection.commit()

            message = "Booking status updated successfully."


    # =========================
    # FILTER BOOKINGS
    # =========================

    booking_filter = request.args.get(
        "filter",
        "received"
    )

    if booking_filter == "completed":

        status_condition = "bookings.status = 'Completed'"

    elif booking_filter == "cancelled":

        status_condition = "bookings.status = 'Cancelled'"

    else:

        booking_filter = "received"

        status_condition = "bookings.status = 'Received'"


    # =========================
    # LOAD BOOKINGS
    # =========================

    sql = f"""
        SELECT
            bookings.*,
            users.name AS customer_name,
            users.email,
            cars.car_name,
            cars.number_plate,
            car_brands.brand_name

        FROM bookings

        JOIN users
            ON bookings.user_id = users.user_id

        JOIN cars
            ON bookings.car_id = cars.car_id

        JOIN car_brands
            ON cars.brand_id = car_brands.brand_id

        WHERE {status_condition}

        ORDER BY bookings.appointment_date ASC
    """

    cursor.execute(sql)

    bookings = cursor.fetchall()


    # =========================
    # LOAD BOOKING ITEMS
    # =========================

    for booking in bookings:

        cursor.execute("""
            SELECT
                service_product.product_name,
                services.service_name,
                booking_items.price

            FROM booking_items

            JOIN service_product
                ON booking_items.product_id =
                   service_product.product_id

            JOIN services
                ON service_product.service_id =
                   services.service_id

            WHERE booking_items.booking_id = %s
        """, (
            booking["booking_id"],
        ))

        booking["items"] = cursor.fetchall()


    cursor.close()
    connection.close()


    return render_template(
        "admin_bookings.html",
        bookings=bookings,
        message=message,
        booking_filter=booking_filter
    )

@app.route("/admin/reports")
def admin_reports():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # TOTAL BOOKINGS
    cursor.execute("SELECT COUNT(*) AS total FROM bookings")
    total_bookings = cursor.fetchone()["total"]

    # RECEIVED
    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM bookings
        WHERE status = 'Received'
    """)
    received_bookings = cursor.fetchone()["total"]

    # COMPLETED
    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM bookings
        WHERE status = 'Completed'
    """)
    completed_bookings = cursor.fetchone()["total"]

    # CANCELLED
    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM bookings
        WHERE status = 'Cancelled'
    """)
    cancelled_bookings = cursor.fetchone()["total"]

    # TOTAL REVENUE FROM COMPLETED BOOKINGS
    cursor.execute("""
        SELECT COALESCE(SUM(total_price), 0) AS revenue
        FROM bookings
        WHERE status = 'Completed'
    """)
    total_revenue = cursor.fetchone()["revenue"]

    # MOST BOOKED SERVICES
    cursor.execute("""
        SELECT services.service_name, COUNT(*) AS booking_count
        FROM booking_items
        JOIN service_product
            ON booking_items.product_id = service_product.product_id
        JOIN services
            ON service_product.service_id = services.service_id
        JOIN bookings
            ON booking_items.booking_id = bookings.booking_id
        WHERE bookings.status != 'Cancelled'
        GROUP BY services.service_id, services.service_name
        ORDER BY booking_count DESC
    """)

    service_report = cursor.fetchall()

    # RECENT BOOKINGS
    cursor.execute("""
        SELECT bookings.booking_id, bookings.appointment_date,
        bookings.total_price, bookings.status,
        users.name AS customer_name,
        cars.car_name, cars.number_plate
        FROM bookings
        JOIN users ON bookings.user_id = users.user_id
        JOIN cars ON bookings.car_id = cars.car_id
        ORDER BY bookings.created_at DESC
        LIMIT 10
    """)

    recent_bookings = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "admin_reports.html",
        total_bookings=total_bookings,
        received_bookings=received_bookings,
        completed_bookings=completed_bookings,
        cancelled_bookings=cancelled_bookings,
        total_revenue=total_revenue,
        service_report=service_report,
        recent_bookings=recent_bookings
    )

@app.context_processor
def load_notifications():

    if "user_id" not in session:
        return {"notifications": [], "unread_count": 0}

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM notifications
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT 10
    """, (session["user_id"],))

    notifications = cursor.fetchall()

    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM notifications
        WHERE user_id = %s
        AND is_read = 0
    """, (session["user_id"],))

    unread_count = cursor.fetchone()["total"]

    cursor.close()
    connection.close()

    return {
        "notifications": notifications,
        "unread_count": unread_count
    }

@app.route("/notification/<int:notification_id>")
def read_notification(notification_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE notifications
        SET is_read = 1
        WHERE notification_id = %s
        AND user_id = %s
    """, (
        notification_id,
        session["user_id"]
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("my_bookings"))

if __name__ == "__main__":
    app.run(debug=True)