# apm0015942-dpd-checkoutms

## Summary

This appears to be a Java Spring service related to Checkout, account, authentication. The primary language is Java. This summary was generated deterministically from metadata, filenames, folders, README signals, and dependency manifests.

## Core Metadata

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/gulshansharma04/apm0015942-dpd-checkoutms |
| Description | Not found |
| Default Branch | master |
| Visibility | PRIVATE |
| Last Updated | 2026-05-11T22:19:23Z |
| Primary Language | Java |
| Repo Type | Java Spring service |
| Application Role | Provides backend service or API behavior using Java and Spring/JAX-RS style signals. |
| Confidence | high (0.95) |

## Languages

- Java
- JavaScript

## Topics

- Not found

## Business Capabilities

- Checkout
- account
- authentication
- billing
- cart
- catalog
- credit_risk
- customer_profile
- entitlements
- identity_access
- messaging
- ordering
- payments
- pricing
- shipping

## Key Directories

- src
- opt
- scripts
- .github
- docs
- etc

## Important Files

- catalog-info.yaml
- changelog.md
- Jenkinsfile
- Jenkinsfile-webhook
- pom.xml
- README.md
- opt/ajsc/etc/config/application.properties
- src/main/docker/Dockerfile

## APIs Or Routes

- GET, POST /v1/address
- POST /v1/address/getAndSaveAddress
- GET /v1/address/getAndSaveAuthDetails
- POST /v1/address/validate
- POST /v1/address/validateServiceAddress
- POST /v1/creditcheck
- GET /v1/creditcheck/confirmDebtPayment
- GET /v1/creditcheck/confirmSecurityFee
- GET, POST /v1/creditcheck/creditData
- POST /v1/creditcheck/validateVerificationQuestions{uuid}
- POST /v1/dtvmdu/searchAccount
- POST /v1/dtvmdu/searchAddress
- POST /v1/fraudcheck/sendpin
- GET /v1/getCreditDetails
- GET /v1/getCreditcheck
- GET, POST /v1/paymentterms/{type}
- GET, POST /v1/state/controller
- POST /v1/state/controller/termsAndConditions
- GET, POST /v1/state/controller/{type}
- GET /v1/terms/content
- GET /v1/terms/getConsentDetails
- POST /v1/users
- GET /v1/users/string/{userId}
- GET /v1/users/{userId}
- GET, POST /v2/creditcheck
- GET /v1/address
- POST /v1/address
- src/main/java/com/att/idp/video/checkout/accessid/resource
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @Path("/v1")
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @POST
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @Path("/accessid{uuid: (/[^/]+?)
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @GET
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @Path("/accessid{uuid:(/[^/]+?)
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @Path("/accessid/validateServiceAssociated")
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java: @Path("/accessid/service-associated/cache")
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestService.java
- src/main/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestServiceImpl.java
- src/main/java/com/att/idp/video/checkout/accountsetup/resource
- src/main/java/com/att/idp/video/checkout/accountsetup/resource/AccountSetupRestService.java: @Path("/checkout/v1/accountSetup")
- src/main/java/com/att/idp/video/checkout/accountsetup/resource/AccountSetupRestService.java: @GET
- src/main/java/com/att/idp/video/checkout/accountsetup/resource/AccountSetupRestService.java: @POST
- src/main/java/com/att/idp/video/checkout/accountsetup/resource/AccountSetupRestService.java
- src/main/java/com/att/idp/video/checkout/accountsetup/resource/AccountSetupRestServiceImpl.java
- src/main/java/com/att/idp/video/checkout/address/resource
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @Path("/v1")
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @POST
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @Path("/address")
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @GET
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @Path("/address/getAndSaveAddress")
- src/main/java/com/att/idp/video/checkout/address/resource/AddressInfoRestService.java: @Path("/address/validate")

## Scheduled Jobs

- src/main/java/com/att/idp/video/checkout/client/CsiClient.java
- src/main/java/com/att/idp/video/checkout/order/helper/Transform.java

## UI Components

- Not found

## Configs

- catalog-info.yaml
- Jenkinsfile
- Jenkinsfile-webhook
- pom.xml
- webhook-config.json
- opt/ajsc/etc/config/AAFUserRoles.properties
- opt/ajsc/etc/config/application-voltage-config.properties
- opt/ajsc/etc/config/application.properties
- opt/ajsc/etc/config/cadi.properties
- opt/ajsc/etc/config/cassandra_cloud_config.properties
- opt/ajsc/etc/config/custom-mdc-headers.properties
- opt/ajsc/etc/config/redis.properties
- opt/ajsc/etc/config/security-filter-config.yaml
- opt/ajsc/etc/config/system.properties
- opt/ajsc/etc/config/schemas/Master_JSON_Schema.json
- opt/ajsc/etc/config/schemas/OCEOrdersSchema_V101.36.json
- src/main/docker/Dockerfile
- src/main/resources/errormessages.properties
- src/main/resources/legalmessages.properties
- src/main/resources/logmessages.properties
- src/main/resources/config/EmailTemplateHelper.properties
- src/main/resources/config/RequestSendEmail.properties
- src/main/resources/config/UnAuthenticatedPaths.properties
- src/test/resources/application-test.properties
- src/test/resources/cassandra_cloud_config.properties
- src/test/resources/testmessages.properties
- src/test/resources/voltage-test.properties

## Database Objects

- opt/ajsc/etc/config/schemas
- opt/ajsc/etc/config/schemas/Master_JSON_Schema.json
- opt/ajsc/etc/config/schemas/OCEOrdersSchema_V101.36.json
- src/main/java/com/att/idp/video/checkout/repository
- src/main/java/com/att/idp/video/checkout/repository/package-info.java
- src/main/java/com/att/idp/video/checkout/repository/UserRepository.java
- src/main/java/com/att/idp/video/checkout/repository/UserRepositoryImpl.java
- src/main/java/com/att/idp/video/checkout/rx/event/repository
- src/main/java/com/att/idp/video/checkout/rx/event/repository/RXEventListenerRepository.java
- src/main/resources/schemas
- src/main/resources/schemas/RemoteSubmitOrder
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/BasicElementDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/CATSTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/CommonComplexTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/CoreLists.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/CoreTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/CustomerInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/Entities.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/OrderDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/ProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/ProgrammingProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.0/TargetInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/BasicElementDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/BroadbandProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/CATSTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/CommonComplexTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/CoreLists.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/CoreTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/CustomerInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/Entities.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/OrderDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/ProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/ProgrammingProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v3.1/TargetInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/BasicElementDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/BroadbandProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/CATSTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/CommonComplexTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/CoreLists.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/CoreTypes.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/CustomerInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/Entities.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/OrderDefinitions.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/ProductInformation.xsd
- src/main/resources/schemas/RemoteSubmitOrder/MessageInterfaces/entities/v4.0/ProgrammingProductInformation.xsd

## External Integrations

- AWS
- Kafka
- Redis

## Dependencies

- CheckoutMs
- dcp-sdk-ms-parent
- dcp-video-cart-storage
- spring-boot-properties-migrator
- commons-io
- spring-boot-starter-data-jpa
- spring-kafka
- opentracing-kafka-client
- spring-kafka-test
- javafaker
- instancio-core
- spring-data-cassandra
- cassandra-driver-core
- clover
- json-simple
- jackson-jq
- spring-cloud-starter-kubernetes-config
- dcp-api-inbound-logging-interceptor
- spring-data-redis
- jedis
- dcp-spring-boot-autoconfigure
- dcp-shutdown-jersey
- dcp-shutdown-actuator
- lombok
- openpojo
- jackson-jq-extra
- json-schema-validator
- json-patch
- velocity-engine-core
- velocity-tools-generic
- opentracing-rxjava-2
- csi_client_InterfaceCustomerApprovalSystem
- dcp-soap-client
- dcp-feature-toggle
- spring-boot-starter-cache
- jackson-dataformat-smile
- jackson-dataformat-xml
- dcp-rest-client
- sol-jms
- javax.jms-api
- spring-jms
- dcp-voltage-core
- dcp-voltage-encrypt
- dcp-voltage-decrypt
- annotations
- dme2
- junit-jupiter-api
- bcprov-jdk15on
- esapi
- log4j
- commons-beanutils-core
- aws-sigv4-auth-cassandra-java-driver-plugin_3
- cxf-rt-frontend-jaxws
- cxf-rt-ws-policy
- cxf-tools-common
- cxf-rt-ws-security
- cxf-rt-transports-http
- javax.ws.rs-api
- commons-lang
- commons-lang3
- dcp-retrievesecrets
- maven-resources-plugin
- maven-compiler-plugin
- groovy-eclipse-compiler
- groovy-eclipse-batch
- maven-jar-plugin
- spring-boot-maven-plugin
- maven-surefire-plugin
- maven-failsafe-plugin
- jacoco-maven-plugin
- pact-jvm-provider-maven_2.11
- swagger-maven-plugin
- docker-maven-plugin
- cxf-codegen-plugin
- cxf-tools-wsdlto-frontend-jaxws
- build-helper-maven-plugin

## Test Locations

- sum_junit_tests.sh
- src/test
- src/test/ist
- src/test/ist/cadevtest
- src/test/ist/cadevtest/CheckoutMs
- src/test/ist/cadevtest/CheckoutMs/lisa.project
- src/test/ist/cadevtest/CheckoutMs/Configs
- src/test/ist/cadevtest/CheckoutMs/Configs/project.config
- src/test/ist/cadevtest/CheckoutMs/Tests
- src/test/ist/cadevtest/CheckoutMs/Tests/HelloTest.rsp
- src/test/ist/cadevtest/CheckoutMs/Tests/HelloTest.tst
- src/test/ist/cadevtest/CheckoutMs/Tests/AuditDocs
- src/test/ist/cadevtest/CheckoutMs/Tests/AuditDocs/DefaultAudit.aud
- src/test/ist/cadevtest/CheckoutMs/Tests/StagingDocs
- src/test/ist/cadevtest/CheckoutMs/Tests/StagingDocs/Run1User1Cycle.stg
- src/test/ist/cadevtest/CheckoutMs/Tests/StagingDocs/Run1User1CyclePF.stg
- src/test/ist/cadevtest/CheckoutMs/Tests/Subprocesses
- src/test/ist/cadevtest/CheckoutMs/Tests/Subprocesses/.keep
- src/test/ist/cadevtest/CheckoutMs/Tests/Suites
- src/test/ist/cadevtest/CheckoutMs/Tests/Suites/AllTestsSuite.ste
- src/test/ist/cadevtest/CheckoutMs/VirtualServices
- src/test/ist/cadevtest/CheckoutMs/VirtualServices/helloVS.vsm
- src/test/ist/cadevtest/CheckoutMs/VirtualServices/Images
- src/test/ist/cadevtest/CheckoutMs/VirtualServices/Images/helloVS.vsi
- src/test/ist/cadevtest/CheckoutMs/VirtualServices/VRScenarios
- src/test/ist/cadevtest/CheckoutMs/VirtualServices/VRScenarios/.keep
- src/test/java
- src/test/java/com
- src/test/java/com/att
- src/test/java/com/att/idp
- src/test/java/com/att/idp/http
- src/test/java/com/att/idp/http/client
- src/test/java/com/att/idp/http/client/DefaultHeadersInterceptorTest.java
- src/test/java/com/att/idp/video
- src/test/java/com/att/idp/video/checkout
- src/test/java/com/att/idp/video/checkout/ApplicationTest.java
- src/test/java/com/att/idp/video/checkout/CheckoutTestUtil.java
- src/test/java/com/att/idp/video/checkout/TestDataGeneratorUtil.java
- src/test/java/com/att/idp/video/checkout/UnitTestSuite.java
- src/test/java/com/att/idp/video/checkout/accessid
- src/test/java/com/att/idp/video/checkout/accessid/manager
- src/test/java/com/att/idp/video/checkout/accessid/manager/AccessIdInfoManagerTest.java
- src/test/java/com/att/idp/video/checkout/accessid/request
- src/test/java/com/att/idp/video/checkout/accessid/request/AccessIdBeanTest.java
- src/test/java/com/att/idp/video/checkout/accessid/request/AccountAndServicesDetailsRequestTest.java
- src/test/java/com/att/idp/video/checkout/accessid/request/LoginProfileTest.java
- src/test/java/com/att/idp/video/checkout/accessid/resource
- src/test/java/com/att/idp/video/checkout/accessid/resource/AccessIdRestServiceImplTest.java
- src/test/java/com/att/idp/video/checkout/accessid/response
- src/test/java/com/att/idp/video/checkout/accessid/response/ValidateServiceAssociatedResponseTest.java

## Owners

- Gulshan Sharma

## Recent Change Summary

GitHub reports the repository was last updated at 2026-05-11T22:19:23Z.

## Requirement Keywords

- account
- account setup
- account details
- auth
- login
- billing
- bill
- bill preference
- installment billing
- payment terms
- cart
- catalog
- checkout
- cart checkout
- submit order
- credit
- credit check
- credit policy
- profile
- personal info
- account profile
- consent
- access id
- accessid
- user access
- roles
- message
- email
- kafka
- order
- order data
- payment
- coupon
- shipping
- service address

## Evidence

- **metadata_source** `repos/repo-list.csv`: Repository metadata source.
- **metadata_source** `gh repo view`: Repository metadata source.
- **readme** `README.md`: README headings and short descriptive lines were used.
- **classification** `pom.xml`: Java Spring service: Java build file contains Spring/JAX-RS web service dependencies.
- **classification** `swagger.json`: Java Spring service: OpenAPI/Swagger file documents 25 route(s).
- **classification** `docs/api-endpoints.md`: Java Spring service: API Markdown documents 26 route heading(s).
- **classification** `opt/ajsc/etc/config/schemas`: database/migration repo: Database/persistence directory found.
- **classification** `src/main/java/com/att/idp/video/checkout/repository`: database/migration repo: Database/persistence directory found.
- **classification** `src/main/java/com/att/idp/video/checkout/repository/UserRepositoryImpl.java`: database/migration repo: Java persistence annotation/repository signal found.
- **classification** `catalog-info.yaml`: config repo: Configuration file found.
- **classification** `Jenkinsfile`: config repo: Configuration file found.
- **classification** `Jenkinsfile-webhook`: config repo: Configuration file found.
- **classification** `Jenkinsfile`: infrastructure repo: Deployment or infrastructure file found.
- **classification** `Jenkinsfile-webhook`: infrastructure repo: Deployment or infrastructure file found.
- **classification** `.github`: infrastructure repo: Infrastructure/deployment directory found.
- **business_capability** `route names`: Matched account using keyword 'account'.
- **business_capability** `route names`: Matched authentication using keyword 'auth'.
- **business_capability** `controller names`: Matched billing using keyword 'billing'.
- **business_capability** `package names`: Matched cart using keyword 'cart'.
- **business_capability** `config names`: Matched catalog using keyword 'catalog'.
- **business_capability** `repo names`: Matched checkout using keyword 'checkout'.
- **business_capability** `route names`: Matched credit_risk using keyword 'credit'.
- **business_capability** `package names`: Matched customer_profile using keyword 'profile'.
- **business_capability** `route names`: Matched entitlements using keyword 'consent'.
- **business_capability** `route names`: Matched identity_access using keyword 'access id'.
- **business_capability** `package names`: Matched messaging using keyword 'message'.
- **business_capability** `controller names`: Matched ordering using keyword 'order'.
- **business_capability** `route names`: Matched payments using keyword 'payment'.
- **business_capability** `controller names`: Matched pricing using keyword 'coupon'.
- **business_capability** `controller names`: Matched shipping using keyword 'shipping'.
- **dependencies** `dependency manifests`: Found 76 dependency name(s).
- **safety** `secret/environment patterns`: Skipped 3 sensitive-looking file(s).
