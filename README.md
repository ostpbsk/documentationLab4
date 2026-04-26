usage:
kafka: sudo docker exec -it d161dd148ebe /opt/kafka/bin/kafka-console-consumer.sh \
                                               --bootstrap-server localhost:9092 \
                                               --topic violations \
                                               --from-beginning
            
redis: redis-cli
