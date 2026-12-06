package Tienda;

import java.util.List;

public interface IPersistence<T> {
    boolean create(T item);

    List<T> read();

    boolean update(T item);

    boolean delete(String id);
}
