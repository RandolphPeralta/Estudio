package Tienda.Domain;

import java.util.List;

public interface IPersistence<T> {
    boolean create(T item);

    List<T> read();

    boolean update(T item);

    boolean delete(String id);
}

// public class PersistenceMemory<T> implements IPersistence<T>{

//     public create(T item) {

//     }
// }