# apm0015942-dpd-videoservicesms

## Summary

This appears to be a Java Spring service related to Digital, account, billing. The primary language is Java. This summary was generated deterministically from metadata, filenames, folders, README signals, and dependency manifests.

## Core Metadata

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/gulshansharma04/apm0015942-dpd-videoservicesms |
| Description | Not found |
| Default Branch | master |
| Visibility | PRIVATE |
| Last Updated | 2026-05-12T08:36:56Z |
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

- Digital
- account
- billing
- checkout
- credit_risk
- identity_access
- messaging

## Key Directories

- src
- opt
- twilio

## Important Files

- Jenkinsfile
- pom.xml
- README.md
- opt/ajsc/etc/config/application.properties
- src/main/docker/Dockerfile

## APIs Or Routes

- src/main/java/com/att/idp/videoservices/resource
- src/main/java/com/att/idp/videoservices/resource/CreditCheckResource.java: @Path("/v1")
- src/main/java/com/att/idp/videoservices/resource/CreditCheckResource.java: @POST
- src/main/java/com/att/idp/videoservices/resource/CreditCheckResource.java: @Path("/unifiedcreditcheck")
- src/main/java/com/att/idp/videoservices/resource/CreditCheckResource.java
- src/main/java/com/att/idp/videoservices/resource/CreditCheckResourceImpl.java
- src/main/java/com/att/idp/videoservices/resource/package-info.java
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java: @Path("/v1")
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java: @POST
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java: @Path("/getPlaylist")
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java: @Path("/cancelVOD")
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java: @Path("/VODHistory")
- src/main/java/com/att/idp/videoservices/resource/TVODResource.java
- src/main/java/com/att/idp/videoservices/resource/TVODResourceImpl.java
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/v1")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @POST
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/sendsms")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/partnertransactions")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/sendsmsevents")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @DELETE
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/deleteSyncMessages")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/updateSMSDeliveryStatus")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/trackSMSDelivery")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/tracksmsoptoutstatus")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/updatesmsoptoutstatus")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/affirmCheckout")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/affirmResendCheckout")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/affirmCheckoutStatus")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @GET
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/dmalookup/{billingAccountNumber}")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/affirmCheckoutStatus/opus")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java: @Path("/affirmCheckoutStatus/dsi")
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResource.java
- src/main/java/com/att/idp/videoservices/resource/VideoServicesResourceImpl.java
- src/main/resources
- src/main/resources/application-voltage-config.properties.local
- src/main/resources/banner.txt
- src/main/resources/errormapping.properties
- src/main/resources/errormessages.properties
- src/main/resources/esapi-java-logging.properties
- src/main/resources/ESAPI.properties
- src/main/resources/logmessages.properties
- src/main/resources/smstext.json
- src/main/resources/validation.properties
- src/main/resources/META-INF
- src/main/resources/META-INF/resources
- src/main/resources/META-INF/resources/videoservicesms
- src/main/resources/META-INF/resources/videoservicesms/att-logo.png
- src/main/resources/META-INF/resources/videoservicesms/swagger
- src/main/resources/META-INF/resources/videoservicesms/swagger/favicon-16x16.png

## Scheduled Jobs

- Not found

## UI Components

- Not found

## Configs

- Jenkinsfile
- pom.xml
- opt/ajsc/etc/config/AAFUserRoles.properties
- opt/ajsc/etc/config/application-voltage-config.properties
- opt/ajsc/etc/config/application.properties
- opt/ajsc/etc/config/audit4j.conf.yaml
- opt/ajsc/etc/config/cadi.properties
- opt/ajsc/etc/config/custom-mdc-headers.properties
- opt/ajsc/etc/config/redis.properties
- opt/ajsc/etc/config/security-filter-config.yaml
- opt/ajsc/etc/config/system.properties
- opt/ajsc/etc/config/voltage_encryption.yaml
- src/main/docker/Dockerfile
- src/main/resources/errormapping.properties
- src/main/resources/errormessages.properties
- src/main/resources/esapi-java-logging.properties
- src/main/resources/ESAPI.properties
- src/main/resources/logmessages.properties
- src/main/resources/smstext.json
- src/main/resources/validation.properties
- src/test/resources/application-test.properties
- src/test/resources/testmessages.properties

## Database Objects

- src/main/java/com/att/idp/videoservices/dmamodels/AccountDmaDetails.java
- src/main/java/com/att/idp/videoservices/dmarepository/DmaLookUpRepository.java
- src/main/resources/schemas
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/CommonDataModel.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/CreditAndValidationCSI.wsdl
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/ErrorResponse-CDM.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/ExecuteUnifiedCreditCheckRequest.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/ExecuteUnifiedCreditCheckResponse.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/MessageHeader-CDM.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/SoapFault-CDM.xsd
- src/main/resources/schemas/csi_CreditAndValidation_270.0_schema/SoapFaultDetails-CDM.xsd

## External Integrations

- Kafka
- Redis
- Twilio

## Dependencies

- VideoServicesMs
- sdk-java-parent
- ojdbc8
- jasypt-spring-boot-starter
- spring-boot-starter-data-jpa
- idp-shutdown-jersey
- idp-shutdown-actuator
- idp-common-utility
- idp-voltage-decrypt
- idp-voltage-encrypt
- twilio
- httpclient
- spring-kafka
- jackson-core
- jackson-annotations
- jackson-databind
- jackson-datatype-jsr310
- slf4j-api
- jaxb-api
- jaxb-runtime
- json
- spring-boot-starter-cache
- jackson-dataformat-smile
- pact-jvm-provider-junit_2.12
- guava
- spring-data-redis
- jedis
- soap-api-client
- ejb-client
- maven-resources-plugin
- maven-jar-plugin
- spring-boot-maven-plugin
- maven-surefire-plugin
- maven-failsafe-plugin
- jacoco-maven-plugin
- pact-jvm-provider-maven_2.11
- swagger-maven-plugin
- maven-compiler-plugin
- groovy-eclipse-compiler
- groovy-eclipse-batch
- docker-maven-plugin
- maven-jaxb2-plugin
- jaxb2-basics
- maven-dependency-plugin
- voltagescript
- voltagetruststore

## Test Locations

- sum_junit_tests.sh
- src/test
- src/test/ist
- src/test/ist/cadevtest
- src/test/ist/cadevtest/VideoServicesMs
- src/test/ist/cadevtest/VideoServicesMs/lisa.project
- src/test/ist/cadevtest/VideoServicesMs/Configs
- src/test/ist/cadevtest/VideoServicesMs/Configs/project.config
- src/test/ist/cadevtest/VideoServicesMs/Tests
- src/test/ist/cadevtest/VideoServicesMs/Tests/HelloTest.rsp
- src/test/ist/cadevtest/VideoServicesMs/Tests/HelloTest.tst
- src/test/ist/cadevtest/VideoServicesMs/Tests/AuditDocs
- src/test/ist/cadevtest/VideoServicesMs/Tests/AuditDocs/DefaultAudit.aud
- src/test/ist/cadevtest/VideoServicesMs/Tests/StagingDocs
- src/test/ist/cadevtest/VideoServicesMs/Tests/StagingDocs/Run1User1Cycle.stg
- src/test/ist/cadevtest/VideoServicesMs/Tests/StagingDocs/Run1User1CyclePF.stg
- src/test/ist/cadevtest/VideoServicesMs/Tests/Subprocesses
- src/test/ist/cadevtest/VideoServicesMs/Tests/Subprocesses/.keep
- src/test/ist/cadevtest/VideoServicesMs/Tests/Suites
- src/test/ist/cadevtest/VideoServicesMs/Tests/Suites/AllTestsSuite.ste
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices/helloVS.vsm
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices/Images
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices/Images/helloVS.vsi
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices/VRScenarios
- src/test/ist/cadevtest/VideoServicesMs/VirtualServices/VRScenarios/.keep
- src/test/java
- src/test/java/com
- src/test/java/com/att
- src/test/java/com/att/idp
- src/test/java/com/att/idp/videoservices
- src/test/java/com/att/idp/videoservices/component
- src/test/java/com/att/idp/videoservices/component/BaseCompTest.java
- src/test/java/com/att/idp/videoservices/component/ComponentTestSuite.java
- src/test/java/com/att/idp/videoservices/component/JavaBeanTester.java
- src/test/java/com/att/idp/videoservices/component/package-info.java
- src/test/java/com/att/idp/videoservices/contract
- src/test/java/com/att/idp/videoservices/contract/package-info.java
- src/test/java/com/att/idp/videoservices/contract/consumer
- src/test/java/com/att/idp/videoservices/contract/consumer/PactConsumerTestSuite.java
- src/test/java/com/att/idp/videoservices/contract/provider
- src/test/java/com/att/idp/videoservices/contract/provider/VerifyPacts.java
- src/test/java/com/att/idp/videoservices/integration
- src/test/java/com/att/idp/videoservices/integration/BaseIntegrationTest.java
- src/test/java/com/att/idp/videoservices/integration/csi
- src/test/java/com/att/idp/videoservices/integration/csi/header
- src/test/java/com/att/idp/videoservices/integration/csi/header/CSIHeaderTest.java
- src/test/java/com/att/idp/videoservices/integration/csi/processor
- src/test/java/com/att/idp/videoservices/integration/csi/processor/CSIEuccProcessorTest.java
- src/test/java/com/att/idp/videoservices/integration/csi/request

## Owners

- Gulshan Sharma

## Recent Change Summary

GitHub reports the repository was last updated at 2026-05-12T08:36:56Z.

## Requirement Keywords

- account
- billing
- checkout
- credit
- credit check
- roles
- message
- messages
- kafka

## Evidence

- **metadata_source** `repos/repo-list.csv`: Repository metadata source.
- **metadata_source** `gh repo view`: Repository metadata source.
- **readme** `README.md`: README headings and short descriptive lines were used.
- **classification** `pom.xml`: Java Spring service: Java build file contains Spring/JAX-RS web service dependencies.
- **classification** `src/main/java/com/att/idp/videoservices/Application.java`: Java Spring service: Spring framework import or controller annotation found.
- **classification** `src/main/java/com/att/idp/videoservices/affirm/client/AffirmClient.java`: Java Spring service: Spring framework import or controller annotation found.
- **classification** `Jenkinsfile`: config repo: Configuration file found.
- **classification** `opt/ajsc/etc/config`: config repo: Configuration-focused directory found.
- **classification** `opt/ajsc/etc/config/application.properties`: config repo: Configuration file found.
- **classification** `src/main/java/com/att/idp/videoservices/dmamodels/AccountDmaDetails.java`: database/migration repo: Java persistence annotation/repository signal found.
- **classification** `src/main/java/com/att/idp/videoservices/dmarepository/DmaLookUpRepository.java`: database/migration repo: Java persistence annotation/repository signal found.
- **classification** `src/main/resources/schemas`: database/migration repo: Database/persistence directory found.
- **classification** `Jenkinsfile`: infrastructure repo: Deployment or infrastructure file found.
- **classification** `src/main/docker/Dockerfile`: infrastructure repo: Deployment or infrastructure file found.
- **business_capability** `route names`: Matched account using keyword 'account'.
- **business_capability** `route names`: Matched billing using keyword 'billing'.
- **business_capability** `route names`: Matched checkout using keyword 'checkout'.
- **business_capability** `route names`: Matched credit_risk using keyword 'credit'.
- **business_capability** `config names`: Matched identity_access using keyword 'roles'.
- **business_capability** `package names`: Matched messaging using keyword 'message'.
- **dependencies** `dependency manifests`: Found 46 dependency name(s).
