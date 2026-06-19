Snowflake deployment steps as of 06-09-2026:

Image repository:

DCI_PYTHON_API_IMAGE_REPO

Image Repository Url:
lacdph-edw.registry.snowflakecomputing.com/dci_dev/dci_python_api/dci_python_api_image_repo


1. Login to snowflake registry:
`echo "<YOUR_PAT>" | docker login lacdph-edw.registry.snowflakecomputing.com -u <YOUR_USERNAME> --password-stdin`

2. Tag image:
`docker tag dci-python-api-server:latest lacdph-edw.registry.snowflakecomputing.com/dci_dev/dci_python_api/dci_python_api_image_repo/dci-python-api-server:latest`

3. Push image:
`docker push lacdph-edw.registry.snowflakecomputing.com/dci_dev/dci_python_api/dci_python_api_image_repo/dci-python-api-server:latest`

4. Service modification:

`
USE DATABASE DCI_DEV;
  USE ROLE DCI_CONTAINER_ROLE;
  USE DATABASE DCI_DEV;
  USE SCHEMA DCI_PYTHON_API;

  ALTER SERVICE dci_python_api_service FROM SPECIFICATION $$
  spec:
      containers:
      - name: server
        image: lacdph-edw.registry.snowflakecomputing.com/dci_dev/dci_python_api/dci_python_api_image_repo/dci-python-api-server:latest
        env:
            PORT: "8000"
      endpoints:
      - name: dci-python-api-endpoint
        port: 8000
        public: true
  $$;
`

5. Restart the service
`
USE ROLE DCI_CONTAINER_ROLE;

USE DATABASE DCI_DEV;

USE SCHEMA DCI_PYTHON_API;
 
ALTER SERVICE dci_python_api_service

FROM SPECIFICATION $$

spec:

    containers:

    - name: server

      image: lacdph-edw.registry.snowflakecomputing.com/dci_dev/dci_python_api/dci_python_api_image_repo/dci-python-api-server:latest

      env:

          PORT: "8000"

    endpoints:

    - name: dci-python-api-endpoint

      port: 8000

      public: true

$$;
`
6. Check status:

`SHOW SERVICES LIKE 'dci_python_api_service';`

7. Retrieve endpoint from service:

`SHOW ENDPOINTS IN SERVICE DCI_DEV.DCI_PYTHON_API.DCI_PYTHON_API_SERVICE;`


8. Get logs

`CALL SYSTEM$GET_SERVICE_LOGS('dci_python_api_service', '0', 'server', 100);`

  The '0' is the instance ID, 'server' is the container name, 100 is the number of log lines.


9. Get service status

`SELECT SYSTEM$GET_SERVICE_STATUS('dci_python_api_service');`

10. If query shows "Table doesn't exist or no permissions" be sure to grant permissions to the DCI_CONTAINER_ROLE:

`GRANT USAGE ON SCHEMA dci_dev.iris_elt_sc TO ROLE DCI_CONTAINER_ROLE;`



