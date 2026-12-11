<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Department | LABTRACK</title>

    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>

<body>

    <div class="container">

        <h2>
            {% if department %}
            Edit Department
            {% else %}
            Add Department
            {% endif %}
        </h2>

        <form method="POST">

            <div class="form-group">
                <label>Department Name</label>

                <input type="text" name="dname" value="{{ department.department_name if department else '' }}"
                    placeholder="Enter department name" required>
            </div>

            <div class="form-group">
                <label>Cost Center</label>

                <input type="text" name="costcenter" value="{{ department.cost_center if department else '' }}"
                    placeholder="Enter cost center">
            </div>

            <div class="form-group">
                <label>Head PI</label>

                <input type="text" name="headpi" value="{{ department.head_pi if department else '' }}"
                    placeholder="Enter Head PI">
            </div>

            <button type="submit">
                {% if department %}
                Update Department
                {% else %}
                Add Department
                {% endif %}
            </button>

            <a href="{{ url_for('department.department_list') }}">
                Cancel
            </a>

        </form>

    </div>

</body>

</html>
